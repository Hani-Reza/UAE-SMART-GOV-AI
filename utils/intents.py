"""
Enterprise-grade Intent Classification System
Hybrid approach with rules and statistical methods
"""

import re
import json
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import numpy as np
from collections import Counter
import logging

from utils.config import SystemConfig

logger = logging.getLogger(__name__)

class IntentClassifier:
    """Professional intent classifier for government service queries"""
    
    def __init__(self, config: SystemConfig = None):
        """
        Initialize intent classifier with comprehensive patterns
        
        Args:
            config: System configuration
        """
        self.config = config or SystemConfig()
        self.patterns = self._load_patterns()
        self.history = []
        
        # Load service categories from config
        self.categories = self.config.SERVICE_CATEGORIES
    
    def _load_patterns(self) -> Dict:
        """Load intent classification patterns from file or defaults"""
        patterns_path = Path(__file__).parent.parent / "data" / "intent_patterns.json"
        
        if patterns_path.exists():
            try:
                with open(patterns_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Failed to load patterns file: {str(e)}")
        
        # Return default patterns
        return self._get_default_patterns()
    
    def _get_default_patterns(self) -> Dict:
        """Get comprehensive default patterns for UAE government services"""
        return {
            "visa_residency": {
                "display_name": "Visa & Residency",
                "patterns": {
                    "en": [
                        r"\bvisa\b", r"\bresidency\b", r"\bemirates id\b", r"\bid card\b",
                        r"\bpassport\b", r"\bentry permit\b", r"\bgolden visa\b", r"\bresident\b",
                        r"\bicp\b", r"\bfederal authority\b", r"\bemployment visa\b", 
                        r"\bfamily visa\b", r"\bvisit visa\b", r"\btransit visa\b",
                        r"\beid\b", r"\bimmigration\b", r"\bforeign affairs\b", r"\bstay\b",
                        r"\boverstay\b", r"\bfine\b.*visa", r"\brenew.*id\b", r"\brenew.*visa\b",
                        r"\bnew.*visa\b", r"\bcancel.*visa\b"
                    ],
                    "ar": [
                        r"تأشيرة", r"إقامة", r"هوية إماراتية", r"جواز سفر", r"تصريح دخول",
                        r"الإقامة الذهبية", r"هيئة الاتحادية", r"الهوية", r"الإقامة", r"تأشيرات",
                        r"الهجرة", r"الإقامة العائلية", r"تأشيرة زيارة", r"تأشيرة عمل",
                        r"تجديد الإقامة", r"إلغاء التأشيرة", r"الإنتهاء", r"العبور"
                    ]
                },
                "weight": 1.5,  # Higher weight for exact matches
                "keywords": ["visa", "residency", "emirates", "id", "passport", "ica"]
            },
            "traffic_vehicles": {
                "display_name": "Traffic & Vehicles",
                "patterns": {
                    "en": [
                        r"\btraffic\b", r"\bfine\b", r"\bvehicle\b", r"\bcar\b", r"\blicense\b",
                        r"\bdriving\b", r"\bplate\b", r"\bregistration\b", r"\bsalik\b",
                        r"\bparking\b", r"\baccident\b", r"\bpolice\b", r"\bdubai police\b",
                        r"\babu dhabi police\b", r"\bvehicle test\b", r"\bdriving test\b",
                        r"\blicense plate\b", r"\bnumber plate\b", r"\btraffic violation\b",
                        r"\bspeed\b.*fine", r"\bred light\b", r"\binsurance\b.*vehicle",
                        r"\bregistration card\b", r"\bownership\b.*transfer"
                    ],
                    "ar": [
                        r"مرور", r"غرامة", r"مركبة", r"سيارة", r"رخصة", r"قيادة", r"لوحة",
                        r"تسجيل", r"سالك", r"مواقف", r"حادث", r"شرطة", r"شرطة دبي",
                        r"شرطة أبوظبي", r"فحص مركبة", r"فحص قيادة", r"لوحة ترخيص", r"رقم لوحة",
                        r"مخالفة مرورية", r"سرعة", r"ضوء أحمر", r"تأمين", r"بطاقة تسجيل",
                        r"نقل ملكية"
                    ]
                },
                "weight": 1.3,
                "keywords": ["traffic", "fine", "vehicle", "license", "police"]
            },
            "business_licensing": {
                "display_name": "Business Licensing",
                "patterns": {
                    "en": [
                        r"\bbusiness\b", r"\blicense\b", r"\bcompany\b", r"\btrade\b",
                        r"\bpermit\b", r"\bcommercial\b", r"\beconomic department\b",
                        r"\bdubai economy\b", r"\bded\b", r"\bfree zone\b", r"\bestablishment\b",
                        r"\bpro license\b", r"\bindustrial\b", r"\bstartup\b", r"\bentrepreneur\b",
                        r"\bregistration\b.*company", r"\bnew business\b", r"\btrade name\b",
                        r"\bactivity\b.*license", r"\brenew.*license\b", r"\bcancel.*license\b",
                        r"\bfees\b.*license", r"\bapproval\b.*business"
                    ],
                    "ar": [
                        r"عمل", r"ترخيص", r"شركة", r"تجارة", r"تصريح", r"تجاري", r"دائرة الاقتصاد",
                        r"اقتصاد دبي", r"منطقة حرة", r"مؤسسة", r"رخصة مهنية", r"صناعي", r"ناشئ",
                        r"ريادة أعمال", r"تسجيل شركة", r"عمل جديد", r"اسم تجاري", r"نشاط",
                        r"تجديد ترخيص", r"إلغاء ترخيص", r"رسوم ترخيص", r"موافقة عمل"
                    ]
                },
                "weight": 1.2,
                "keywords": ["business", "license", "company", "trade", "ded"]
            },
            "utilities": {
                "display_name": "Utilities",
                "patterns": {
                    "en": [
                        r"\belectricity\b", r"\bwater\b", r"\bdewa\b", r"\baddc\b", r"\butility\b",
                        r"\bbill\b", r"\bpayment\b", r"\bconnection\b", r"\bdisconnection\b",
                        r"\bfewa\b", r"\bsewa\b", r"\bhousing fee\b", r"\bchiller\b", r"\bac\b",
                        r"\belectric\b.*bill", r"\bwater\b.*bill", r"\bpay\b.*bill", 
                        r"\btransfer\b.*dewa", r"\bmeter\b.*reading", r"\bnew\b.*connection",
                        r"\bdisconnect\b.*service", r"\bcomplaint\b.*utility"
                    ],
                    "ar": [
                        r"كهرباء", r"ماء", r"ديوا", r"هيئة الكهرباء", r"فاتورة", r"دفع", r"اتصال",
                        r"فصل", r"فوا", r"سعوا", r"رسوم سكن", r"تبريد", r"مكيف", r"فاتورة كهرباء",
                        r"فاتورة ماء", r"دفع فاتورة", r"نقل ديوا", r"قراءة عداد", r"اتصال جديد",
                        r"فصل خدمة", r"شكوى خدمة"
                    ]
                },
                "weight": 1.2,
                "keywords": ["dewa", "addc", "electricity", "water", "bill"]
            },
            "general": {
                "display_name": "General Information",
                "patterns": {
                    "en": [
                        r"\bgovernment\b", r"\bservice\b", r"\binformation\b", r"\buae\b",
                        r"\bdubai\b", r"\babu dhabi\b", r"\boffice\b.*hour", r"\bcontact\b",
                        r"\blocation\b", r"\baddress\b", r"\bwebsite\b", r"\bhelp\b", 
                        r"\bsupport\b", r"\bassistance\b", r"\bgeneral\b", r"\bpublic\b",
                        r"\bofficial\b", r"\bportal\b", r"\bonline\b", r"\bdigital\b",
                        r"\bsmart\b.*government", r"\buae\b.*government"
                    ],
                    "ar": [
                        r"حكومة", r"خدمة", r"معلومات", r"الإمارات", r"دبي", r"أبوظبي",
                        r"ساعات الدوام", r"اتصال", r"موقع", r"عنوان", r"موقع إلكتروني",
                        r"مساعدة", r"دعم", r"مساعدة", r"عام", r"عامة", r"رسمي", r"بوابة",
                        r"إلكتروني", r"رقمي", r"ذكي", r"حكومة ذكية"
                    ]
                },
                "weight": 1.0,
                "keywords": ["government", "service", "information", "uae"]
            }
        }
    
    def classify(self, query: str) -> str:
        """
        Classify user query into service category with confidence
        
        Args:
            query: User input text
            
        Returns:
            Category display name
        """
        if not query or len(query.strip()) < self.config.MIN_QUERY_LENGTH:
            return "General Information"
        
        query_lower = query.lower().strip()
        
        # Store in history for pattern learning
        self.history.append(query_lower)
        if len(self.history) > 100:  # Keep last 100 queries
            self.history.pop(0)
        
        # Calculate scores for each category
        scores = self._calculate_scores(query_lower, query)
        
        # Get best matching category
        best_category = self._select_best_category(scores)
        
        logger.debug(f"Query: '{query}' -> Category: {best_category} (Scores: {scores})")
        
        return best_category
    
    def _calculate_scores(self, query_lower: str, original_query: str) -> Dict[str, float]:
        """Calculate match scores for all categories"""
        scores = {}
        
        for category_id, category_data in self.patterns.items():
            score = 0.0
            
            # Check English patterns
            for pattern in category_data["patterns"]["en"]:
                matches = re.findall(pattern, query_lower, re.IGNORECASE)
                if matches:
                    score += len(matches) * category_data.get("weight", 1.0)
            
            # Check Arabic patterns
            for pattern in category_data["patterns"]["ar"]:
                matches = re.findall(pattern, original_query)
                if matches:
                    score += len(matches) * category_data.get("weight", 1.0) * 1.5  # Bonus for Arabic
            
            # Check keyword presence
            keywords = category_data.get("keywords", [])
            for keyword in keywords:
                if keyword in query_lower:
                    score += 0.5
            
            # Add base score to avoid zero
            score += 0.1
            
            scores[category_id] = score
        
        return scores
    
    def _select_best_category(self, scores: Dict[str, float]) -> str:
        """Select the best category based on scores"""
        if not scores:
            return "General Information"
        
        # Get category with highest score
        best_category_id = max(scores, key=scores.get)
        best_score = scores[best_category_id]
        
        # If score is too low, default to General
        if best_score < 0.5:
            return "General Information"
        
        # Return display name
        return self.patterns.get(best_category_id, {}).get("display_name", "General Information")
    
    def get_confidence(self, query: str, category: str) -> float:
        """
        Calculate confidence score for classification
        
        Args:
            query: User input
            category: Assigned category (display name)
            
        Returns:
            Confidence score between 0 and 1
        """
        # Find category ID from display name
        category_id = None
        for cat_id, cat_data in self.patterns.items():
            if cat_data["display_name"] == category:
                category_id = cat_id
                break
        
        if not category_id:
            return 0.5  # Default confidence
        
        query_lower = query.lower()
        category_data = self.patterns[category_id]
        
        # Calculate pattern matches
        pattern_matches = 0
        total_patterns = 0
        
        # Count English pattern matches
        for pattern in category_data["patterns"]["en"]:
            total_patterns += 1
            if re.search(pattern, query_lower, re.IGNORECASE):
                pattern_matches += 1
        
        # Count Arabic pattern matches
        for pattern in category_data["patterns"]["ar"]:
            total_patterns += 1
            if re.search(pattern, query):
                pattern_matches += 1
        
        # Calculate base confidence
        if total_patterns > 0:
            base_confidence = pattern_matches / total_patterns
        else:
            base_confidence = 0.0
        
        # Adjust based on query length and specificity
        query_words = len(query.split())
        length_factor = min(1.0, query_words / 10)  # Longer queries tend to be more specific
        
        # Adjust based on keyword matches
        keyword_matches = 0
        keywords = category_data.get("keywords", [])
        for keyword in keywords:
            if keyword in query_lower:
                keyword_matches += 1
        
        keyword_factor = keyword_matches / max(len(keywords), 1)
        
        # Final confidence calculation
        confidence = (base_confidence * 0.6 + length_factor * 0.2 + keyword_factor * 0.2)
        
        # Apply sigmoid-like function to make extreme values less extreme
        confidence = 1 / (1 + np.exp(-10 * (confidence - 0.5)))
        
        return round(confidence, 2)
    
    def get_category_details(self, category: str) -> Dict:
        """Get detailed information about a category"""
        for category_id, category_data in self.patterns.items():
            if category_data["display_name"] == category:
                return {
                    "id": category_id,
                    "display_name": category_data["display_name"],
                    "description": self.categories.get(category_id, {}).get("description", ""),
                    "icon": self.categories.get(category_id, {}).get("icon", "ℹ️"),
                    "keywords": category_data.get("keywords", []),
                    "example_queries": self._get_example_queries(category_id)
                }
        
        return {}
    
    def _get_example_queries(self, category_id: str) -> List[str]:
        """Get example queries for a category"""
        examples = {
            "visa_residency": [
                "How to renew my Emirates ID?",
                "What are the requirements for a family visa?",
                "Golden visa eligibility criteria",
                "How to check visa status online?"
            ],
            "traffic_vehicles": [
                "How to pay traffic fines online?",
                "Vehicle registration renewal process",
                "Driving license test requirements",
                "How to get a new number plate?"
            ],
            "business_licensing": [
                "Steps to start a business in Dubai",
                "Free zone company setup requirements",
                "How to renew trade license?",
                "Business license fees and charges"
            ],
            "utilities": [
                "How to transfer DEWA to new tenant?",
                "ADDC bill payment methods",
                "How to apply for new electricity connection?",
                "Utility bill dispute process"
            ],
            "general": [
                "UAE government office hours",
                "How to contact government departments?",
                "Online government services portal",
                "Smart government initiatives"
            ]
        }
        
        return examples.get(category_id, ["Example queries not available"])
    
    def analyze_query(self, query: str) -> Dict:
        """Complete analysis of a query"""
        category = self.classify(query)
        confidence = self.get_confidence(query, category)
        details = self.get_category_details(category)
        
        return {
            "query": query,
            "category": category,
            "confidence": confidence,
            "category_details": details,
            "query_length": len(query),
            "word_count": len(query.split()),
            "contains_arabic": bool(re.search(r'[\u0600-\u06FF]', query))
        }
    
    def save_patterns(self, filepath: Path = None):
        """Save patterns to JSON file"""
        if filepath is None:
            filepath = Path(__file__).parent.parent / "data" / "intent_patterns.json"
        
        # Ensure directory exists
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.patterns, f, ensure_ascii=False, indent=2)
    
    def learn_from_feedback(self, query: str, correct_category: str):
        """Learn from user feedback to improve classification"""
        # Simple learning: add query words to category patterns
        query_words = query.lower().split()
        
        # Find category ID
        for category_id, category_data in self.patterns.items():
            if category_data["display_name"] == correct_category:
                # Add new words to keywords
                for word in query_words:
                    if len(word) > 3 and word not in category_data.get("keywords", []):
                        category_data.setdefault("keywords", []).append(word)
                
                # Limit keywords list size
                if "keywords" in category_data:
                    category_data["keywords"] = category_data["keywords"][:50]
                
                break
        
        logger.info(f"Learned from feedback: '{query}' -> {correct_category}")