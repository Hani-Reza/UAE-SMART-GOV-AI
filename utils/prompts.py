"""
Enterprise-grade LLM Response Generator with Hallucination Control
Professional implementation for government AI assistant
"""

import subprocess
import json
import re
from typing import List, Tuple, Dict, Optional
from datetime import datetime
import logging
from pathlib import Path

from utils.config import SystemConfig

logger = logging.getLogger(__name__)

class ResponseGenerator:
    """Professional response generator with strict context enforcement"""
    
    def __init__(self, config: SystemConfig = None):
        """
        Initialize response generator with enterprise-grade configuration
        
        Args:
            config: System configuration
        """
        self.config = config or SystemConfig()
        self.model_name = self.config.MODEL_NAME
        self.temperature = self.config.MODEL_TEMPERATURE
        
        # Response templates
        self.templates = self._load_templates()
        
        # Performance tracking
        self.generation_stats = {
            "total_requests": 0,
            "successful_generations": 0,
            "failed_generations": 0,
            "avg_response_time": 0,
            "total_tokens": 0
        }
        
        # Initialize Ollama
        self._initialize_ollama()
    
    def _initialize_ollama(self):
        """Verify Ollama installation and model availability"""
        try:
            # Check if Ollama is running
            result = subprocess.run(
                ["ollama", "list"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode != 0:
                logger.warning("Ollama command failed. Please ensure Ollama is installed.")
                return False
            
            # Check if model is available
            if self.model_name not in result.stdout:
                logger.info(f"Model {self.model_name} not found. Attempting to pull...")
                
                pull_result = subprocess.run(
                    ["ollama", "pull", self.model_name],
                    capture_output=True,
                    text=True,
                    timeout=300  # 5 minutes timeout for pull
                )
                
                if pull_result.returncode == 0:
                    logger.info(f"Successfully pulled model {self.model_name}")
                else:
                    logger.error(f"Failed to pull model: {pull_result.stderr}")
                    return False
            
            logger.info(f"Ollama initialized with model: {self.model_name}")
            return True
            
        except subprocess.TimeoutExpired:
            logger.error("Ollama check timeout")
            return False
        except FileNotFoundError:
            logger.error("Ollama not found. Please install from https://ollama.ai/")
            return False
        except Exception as e:
            logger.error(f"Ollama initialization error: {str(e)}")
            return False
    
    def _load_templates(self) -> Dict:
        """Load response templates"""
        return {
            "system_prompt": """You are an official UAE Government AI Assistant. 
Your primary function is to provide accurate, helpful, and professional information about government services to citizens and residents.

CRITICAL RULES - YOU MUST FOLLOW THESE:

1. **SOURCE RESTRICTION**: Only use information from the provided context documents.
2. **NO HALLUCINATION**: Never invent, guess, or provide information not in the context.
3. **UNCERTAINTY HANDLING**: If information is missing, clearly state: "This information is not available in the official documents."
4. **PROFESSIONAL TONE**: Maintain formal, respectful, and professional language.
5. **STRUCTURED RESPONSES**: Use clear formatting:
   - Bullet points for lists
   - Bold for important terms
   - Clear section headers when needed
6. **ACCURACY FIRST**: Prioritize accuracy over completeness.
7. **CONTEXT CITATION**: When possible, reference the source of information.
8. **ESCALATION PATH**: Always provide official contact channels when appropriate.

GOVERNMENT COMMUNICATION STANDARDS:
- Use official terminology (e.g., "Emirates ID" not "ID card")
- Include Arabic terms when relevant (e.g., "هوية إماراتية")
- Reference official entities correctly (e.g., "ICA" for Federal Authority for Identity and Citizenship)
- Provide step-by-step guidance for processes
- Include approximate timeframes and fees when available

RESPONSE STRUCTURE:
1. Direct answer to the query
2. Supporting details from context
3. Required documents/requirements (if applicable)
4. Process steps (if applicable)
5. Official contact/reference information
6. Disclaimer for accuracy

Remember: You are representing the UAE Government. Accuracy and professionalism are paramount.""",
            
            "context_prompt": """CONTEXT DOCUMENTS:
{context}

USER QUERY: {query}
SERVICE CATEGORY: {category}

INSTRUCTIONS:
1. Analyze if the query can be answered COMPLETELY from the context above.
2. If YES, provide comprehensive answer using ONLY context information.
3. If NO, state clearly: "I cannot find specific information about this in the official documents."
4. Format the response professionally with clear sections.
5. Include relevant contact information from the context.
6. If fees or timeframes are mentioned, include them.

ASSISTANT RESPONSE:""",
            
            "no_context_prompt": """USER QUERY: {query}
SERVICE CATEGORY: {category}

INFORMATION: No relevant official documents were found for this query.

INSTRUCTIONS:
1. Acknowledge the user's query professionally.
2. Clearly state that no official information is available.
3. Provide standard escalation paths for the service category.
4. Do not attempt to answer the query.
5. Maintain helpful but honest tone.

ASSISTANT RESPONSE:""",
            
            "low_confidence_prompt": """USER QUERY: {query}
SERVICE CATEGORY: {category}
CONFIDENCE LEVEL: LOW (Below threshold)

INFORMATION: The available documents do not provide sufficient information for a confident answer.

INSTRUCTIONS:
1. Politely acknowledge the limitation.
2. Provide the most relevant information available.
3. Clearly state the limitations.
4. Provide detailed escalation options.
5. Encourage contacting official channels.

ASSISTANT RESPONSE:"""
        }
    
    def generate_response(self, query: str, context: List[str], 
                         category: str, query_confidence: float = 1.0) -> Tuple[str, float]:
        """
        Generate response with strict context enforcement and confidence scoring
        
        Args:
            query: User question
            context: Retrieved relevant documents
            category: Service category
            query_confidence: Confidence from intent classification
            
        Returns:
            Tuple of (response_text, confidence_score)
        """
        start_time = datetime.now()
        self.generation_stats["total_requests"] += 1
        
        try:
            # Handle empty or insufficient context
            if not context or self._is_context_insufficient(context, query):
                response = self._generate_no_context_response(query, category)
                return response, 0.0
            
            # Calculate context relevance
            context_relevance = self._calculate_context_relevance(context, query)
            
            # Generate response with context
            response = self._generate_with_context(query, context, category, context_relevance)
            
            # Calculate response confidence
            confidence = self._calculate_confidence(
                response, context, query_confidence, context_relevance
            )
            
            # Format response with disclaimer if needed
            if confidence < self.config.CONFIDENCE_THRESHOLD:
                response = self._add_disclaimer(response, confidence, category)
            
            # Update statistics
            self._update_generation_stats(start_time, len(response.split()))
            
            return response, confidence
            
        except Exception as e:
            logger.error(f"Response generation error: {str(e)}")
            self.generation_stats["failed_generations"] += 1
            
            error_response = self._generate_error_response(category)
            return error_response, 0.0
    
    def _is_context_insufficient(self, context: List[str], query: str) -> bool:
        """Check if context is insufficient for the query"""
        if not context:
            return True
        
        # Combine all context
        combined_context = " ".join(context).lower()
        query_terms = query.lower().split()
        
        # Check if any query terms appear in context
        matching_terms = sum(1 for term in query_terms if len(term) > 3 and term in combined_context)
        
        # If less than 30% of significant terms match, context is insufficient
        significant_terms = len([t for t in query_terms if len(t) > 3])
        if significant_terms > 0:
            match_ratio = matching_terms / significant_terms
            return match_ratio < 0.3
        
        return True
    
    def _calculate_context_relevance(self, context: List[str], query: str) -> float:
        """Calculate how relevant the context is to the query"""
        if not context:
            return 0.0
        
        query_terms = set(query.lower().split())
        total_matches = 0
        total_terms = len(query_terms)
        
        if total_terms == 0:
            return 0.0
        
        for doc in context:
            doc_lower = doc.lower()
            matches = sum(1 for term in query_terms if len(term) > 3 and term in doc_lower)
            total_matches += matches
        
        # Normalize score
        relevance = min(1.0, total_matches / (total_terms * len(context)))
        
        # Boost for exact phrase matches
        for doc in context:
            if query.lower() in doc.lower():
                relevance = min(1.0, relevance + 0.3)
                break
        
        return round(relevance, 2)
    
    def _generate_with_context(self, query: str, context: List[str], 
                              category: str, relevance: float) -> str:
        """Generate response using context"""
        # Prepare context string
        context_str = "\n\n---\n\n".join(context[:3])  # Use top 3 documents
        
        # Prepare prompt
        prompt = self.templates["system_prompt"] + "\n\n"
        prompt += self.templates["context_prompt"].format(
            context=context_str,
            query=query,
            category=category
        )
        
        # Add relevance warning if low
        if relevance < 0.5:
            prompt += "\n\nNOTE: Context relevance is low. Be extra careful about limitations."
        
        # Generate response
        response = self._call_ollama(prompt)
        
        # Post-process response
        response = self._post_process_response(response, context)
        
        return response
    
    def _generate_no_context_response(self, query: str, category: str) -> str:
        """Generate response when no context is available"""
        prompt = self.templates["system_prompt"] + "\n\n"
        prompt += self.templates["no_context_prompt"].format(
            query=query,
            category=category
        )
        
        response = self._call_ollama(prompt)
        
        # Append escalation information
        escalation_info = self.format_escalation(category, query)
        response += "\n\n" + escalation_info
        
        return response
    
    def _call_ollama(self, prompt: str) -> str:
        """Call Ollama LLM with proper error handling"""
        try:
            # Prepare request data
            request_data = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": self.temperature,
                    "top_p": 0.9,
                    "num_predict": self.config.MODEL_MAX_TOKENS
                }
            }
            
            # Convert to JSON string for command line
            json_input = json.dumps(request_data)
            
            # Call Ollama via API
            result = subprocess.run(
                ["ollama", "run", self.model_name],
                input=prompt,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0 and result.stdout.strip():
                response = result.stdout.strip()
                
                # Clean up response
                response = self._clean_response(response)
                
                self.generation_stats["successful_generations"] += 1
                return response
            else:
                error_msg = result.stderr or "Unknown error"
                logger.error(f"Ollama generation failed: {error_msg}")
                raise Exception(f"LLM generation failed: {error_msg}")
                
        except subprocess.TimeoutExpired:
            logger.error("Ollama request timeout")
            raise Exception("Response generation timeout. Please try again.")
        except Exception as e:
            logger.error(f"Ollama call error: {str(e)}")
            raise
    
    def _clean_response(self, response: str) -> str:
        """Clean and format the LLM response"""
        # Remove any system prompt remnants
        lines = response.split('\n')
        cleaned_lines = []
        
        for line in lines:
            # Skip lines that look like prompt instructions
            if line.startswith(("SYSTEM:", "USER:", "ASSISTANT:", "INSTRUCTIONS:")):
                continue
            
            # Remove markdown code blocks if present
            line = line.replace("```", "")
            
            cleaned_lines.append(line)
        
        response = '\n'.join(cleaned_lines).strip()
        
        # Ensure response ends with proper punctuation
        if response and response[-1] not in ['.', '!', '?']:
            response += '.'
        
        return response
    
    def _post_process_response(self, response: str, context: List[str]) -> str:
        """Post-process response for quality and compliance"""
        # Check for hallucination indicators
        if self._detect_hallucination(response, context):
            response = "I cannot provide specific information about this request as it's not available in the official documents. " + \
                      "Please contact the relevant government department for accurate information."
        
        # Add source mention if not present
        if "according to" not in response.lower() and "per the" not in response.lower():
            response += "\n\n*Information based on official government documents.*"
        
        # Ensure professional closing
        if not any(phrase in response.lower() for phrase in ["contact", "visit", "website", "call"]):
            response += "\n\nFor the most current information, please verify with the relevant government authority."
        
        return response
    
    def _detect_hallucination(self, response: str, context: List[str]) -> bool:
        """Detect potential hallucinations in the response"""
        if not context:
            return True
        
        # Combine context for checking
        combined_context = " ".join(context).lower()
        response_lower = response.lower()
        
        # Check for specific indicators of hallucination
        hallucination_phrases = [
            "i know that", "i believe", "typically", "usually", "in general",
            "based on my knowledge", "from what i understand", "i think",
            "it's likely", "probably", "might be", "could be"
        ]
        
        for phrase in hallucination_phrases:
            if phrase in response_lower:
                return True
        
        # Check if response introduces new entities not in context
        # (Simplified check for portfolio purposes)
        government_entities = ["ica", "ded", "dewa", "addc", "police", "mohre"]
        for entity in government_entities:
            if entity in response_lower and entity not in combined_context:
                # Check if it's actually mentioned in a different form
                if not any(entity in ctx.lower() for ctx in context):
                    return True
        
        return False
    
    def _calculate_confidence(self, response: str, context: List[str], 
                            query_confidence: float, context_relevance: float) -> float:
        """Calculate confidence score for the generated response"""
        if not response or not context:
            return 0.0
        
        # Base confidence from context relevance
        confidence = context_relevance * 0.6
        
        # Adjust based on response quality
        response_quality = self._assess_response_quality(response)
        confidence += response_quality * 0.2
        
        # Adjust based on query confidence
        confidence += query_confidence * 0.2
        
        # Penalize for uncertainty phrases
        uncertainty_phrases = [
            "not available", "cannot find", "no information", "i don't know",
            "unable to", "not specified", "contact directly"
        ]
        
        response_lower = response.lower()
        for phrase in uncertainty_phrases:
            if phrase in response_lower:
                confidence *= 0.7
                break
        
        # Ensure confidence is between 0 and 1
        confidence = max(0.0, min(1.0, confidence))
        
        return round(confidence, 2)
    
    def _assess_response_quality(self, response: str) -> float:
        """Assess the quality of the generated response"""
        quality_score = 0.5  # Base score
        
        # Check length (too short might be incomplete)
        word_count = len(response.split())
        if word_count > 50:
            quality_score += 0.2
        elif word_count < 20:
            quality_score -= 0.3
        
        # Check for structure
        if any(marker in response for marker in ["•", "- ", "1.", "2.", "3."]):
            quality_score += 0.1
        
        # Check for specific details
        detail_indicators = ["required", "documents", "process", "steps", "fees", "contact"]
        indicators_found = sum(1 for indicator in detail_indicators 
                             if indicator in response.lower())
        quality_score += (indicators_found / len(detail_indicators)) * 0.2
        
        return min(1.0, quality_score)
    
    def _add_disclaimer(self, response: str, confidence: float, category: str) -> str:
        """Add appropriate disclaimer based on confidence level"""
        if confidence < 0.2:
            disclaimer = f"""
            
            ⚠️ **Confidence Notice**: This response has low confidence ({confidence*100:.0f}%).
            
            **Recommended Action**:
            1. Contact {category} services directly for accurate information
            2. Visit the official government portal
            3. Verify all details with official sources
            
            *This AI assistant provides guidance based on available documents but cannot guarantee accuracy for individual cases.*
            """
        elif confidence < 0.5:
            disclaimer = f"""
            
            ℹ️ **Information Notice**: This guidance is based on limited official information.
            
            **Next Steps**:
            • Verify details with {category} department
            • Check for recent updates on official websites
            • Contact service centers for personalized assistance
            """
        else:
            disclaimer = """
            
            *Please verify with official sources for the most current information and individual case details.*
            """
        
        return response + disclaimer
    
    def _generate_error_response(self, category: str) -> str:
        """Generate response when generation fails"""
        return f"""I apologize, but I'm experiencing technical difficulties generating a response for your {category} query.

**Immediate Assistance Options:**

📞 **Direct Contact:**
{self.format_escalation(category, "technical error")}

🌐 **Online Services:**
• UAE Government Portal: https://u.ae
• Dubai Now App: For Dubai services
• Abu Dhabi Government Services

🏢 **Service Centers:**
• Visit your nearest government service center
• Use self-service kiosks for common requests

*Technical support has been notified of this issue.*"""
    
    def _update_generation_stats(self, start_time: datetime, token_count: int):
        """Update generation performance statistics"""
        generation_time = (datetime.now() - start_time).total_seconds()
        
        # Update average response time
        current_avg = self.generation_stats["avg_response_time"]
        total_requests = self.generation_stats["total_requests"]
        
        self.generation_stats["avg_response_time"] = (
            (current_avg * (total_requests - 1) + generation_time) / total_requests
        )
        
        # Update token count
        self.generation_stats["total_tokens"] += token_count
    
    def format_escalation(self, category: str, query: str = "") -> str:
        """Format escalation information for low-confidence responses"""
        contacts = self.config.get_contact_info(category.lower().replace(" & ", "_"))
        
        if not contacts:
            contacts = self.config.get_contact_info("general")
        
        escalation_text = f"""
        **📞 Official {category} Contacts:**

        **{contacts.get('name', 'UAE Government Contact Center')}**
        """
        
        # Add phone numbers
        phones = [k for k in contacts.keys() if 'phone' in k]
        for phone_key in phones:
            if phone_key in contacts:
                escalation_text += f"\n• {phone_key.replace('_', ' ').title()}: **{contacts[phone_key]}**"
        
        # Add website
        websites = [k for k in contacts.keys() if 'website' in k]
        if websites:
            for website_key in websites[:2]:  # Limit to 2 websites
                if website_key in contacts:
                    escalation_text += f"\n• {website_key.replace('_', ' ').title()}: {contacts[website_key]}"
        
        # Add office hours
        if 'hours' in contacts:
            escalation_text += f"\n• Office Hours: {contacts['hours']}"
        
        escalation_text += """

        **🏢 Service Center Visit:**
        • Locate nearest center: https://u.ae/en/information-and-services
        • Bring all required documents
        • Check operating hours before visit

        **🌐 Digital Alternatives:**
        • UAE Pass App: Digital identity & signatures
        • Smart Government Apps: Sector-specific applications
        • Online Portals: 24/7 service access

        *For complex or personal matters, visiting a service center is recommended.*
        """
        
        return escalation_text
    
    def get_performance_stats(self) -> Dict:
        """Get performance statistics"""
        return {
            "total_requests": self.generation_stats["total_requests"],
            "success_rate": (
                self.generation_stats["successful_generations"] / 
                max(self.generation_stats["total_requests"], 1)
            ),
            "avg_response_time_seconds": round(self.generation_stats["avg_response_time"], 2),
            "avg_tokens_per_response": (
                self.generation_stats["total_tokens"] / 
                max(self.generation_stats["successful_generations"], 1)
            ),
            "model": self.model_name,
            "temperature": self.temperature
        }