"""
Enterprise-grade Document Retriever with FAISS
Professional implementation for government document retrieval
"""

import faiss
import numpy as np
from pathlib import Path
import pickle
import hashlib
import json
from typing import List, Dict, Tuple, Optional, Any
import logging
from datetime import datetime

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document
from langchain.vectorstores import FAISS
from langchain.vectorstores.base import VectorStoreRetriever

from utils.config import SystemConfig

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GovernmentRetriever:
    """Professional document retriever for government services"""
    
    def __init__(self, config: SystemConfig = None):
        """
        Initialize retriever with configuration
        
        Args:
            config: System configuration object
        """
        self.config = config or SystemConfig()
        
        # Initialize embeddings
        self.embeddings = self._initialize_embeddings()
        
        # Initialize storage
        self.vector_store = None
        self.documents = []
        self.document_metadata = {}
        self.category_index = {}
        
        # Performance tracking
        self.retrieval_stats = {
            "total_queries": 0,
            "avg_retrieval_time": 0,
            "cache_hits": 0,
            "cache_misses": 0
        }
        
        # Cache for frequent queries
        self.query_cache = {}
        self.max_cache_size = 100
    
    def _initialize_embeddings(self) -> HuggingFaceEmbeddings:
        """Initialize HuggingFace embeddings with proper configuration"""
        return HuggingFaceEmbeddings(
            model_name=self.config.EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={
                'normalize_embeddings': True,
            }
        )
    
    def load_documents(self) -> bool:
        """
        Load and index all government documents
        
        Returns:
            Success status
        """
        try:
            logger.info("Loading government documents...")
            
            # Check if pre-built index exists
            if self._load_existing_index():
                logger.info("Loaded existing vector index")
                return True
            
            # Load raw documents
            documents = self._load_raw_documents()
            if not documents:
                logger.error("No documents found in data directory")
                return False
            
            # Process and chunk documents
            processed_docs = self._process_documents(documents)
            self.documents = processed_docs
            
            # Build vector index
            self._build_vector_index(processed_docs)
            
            # Save index for future use
            self._save_index()
            
            logger.info(f"Successfully loaded {len(processed_docs)} document chunks")
            return True
            
        except Exception as e:
            logger.error(f"Failed to load documents: {str(e)}")
            return False
    
    def _load_raw_documents(self) -> List[Document]:
        """Load documents from data directory"""
        documents = []
        
        # Supported file types
        supported_extensions = ['.txt', '.md', '.pdf', '.docx']
        
        for file_path in self.config.DOCS_DIR.glob("*"):
            if file_path.suffix.lower() in supported_extensions:
                try:
                    content = self._read_file(file_path)
                    
                    # Extract category from filename
                    category = self._extract_category(file_path.stem)
                    
                    # Create document with metadata
                    doc = Document(
                        page_content=content,
                        metadata={
                            "source": str(file_path.name),
                            "category": category,
                            "doc_id": self._generate_doc_id(content),
                            "file_type": file_path.suffix.lower(),
                            "load_time": datetime.now().isoformat(),
                            "word_count": len(content.split())
                        }
                    )
                    documents.append(doc)
                    
                    logger.debug(f"Loaded document: {file_path.name} ({category})")
                    
                except Exception as e:
                    logger.warning(f"Failed to load {file_path}: {str(e)}")
        
        return documents
    
    def _read_file(self, file_path: Path) -> str:
        """Read content from different file types"""
        suffix = file_path.suffix.lower()
        
        if suffix == '.txt' or suffix == '.md':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        elif suffix == '.pdf':
            # Simple PDF reading (for portfolio purposes)
            # In production, use PyPDF2 or pdfplumber
            try:
                import PyPDF2
                with open(file_path, 'rb') as f:
                    pdf_reader = PyPDF2.PdfReader(f)
                    text = ""
                    for page in pdf_reader.pages:
                        text += page.extract_text()
                    return text
            except ImportError:
                return f"PDF content from {file_path.name}"
        
        elif suffix == '.docx':
            # Simple DOCX reading
            try:
                import docx
                doc = docx.Document(file_path)
                return "\n".join([para.text for para in doc.paragraphs])
            except ImportError:
                return f"DOCX content from {file_path.name}"
        
        else:
            return ""
    
    def _extract_category(self, filename: str) -> str:
        """Extract category from filename"""
        filename_lower = filename.lower()
        
        category_mapping = {
            "visa": "Visa & Residency",
            "residency": "Visa & Residency",
            "traffic": "Traffic & Vehicles",
            "vehicle": "Traffic & Vehicles",
            "business": "Business Licensing",
            "license": "Business Licensing",
            "utility": "Utilities",
            "dewa": "Utilities",
            "addc": "Utilities",
            "general": "General Information"
        }
        
        for key, category in category_mapping.items():
            if key in filename_lower:
                return category
        
        return "General Information"
    
    def _generate_doc_id(self, content: str) -> str:
        """Generate unique document ID"""
        return hashlib.md5(content.encode()).hexdigest()[:12]
    
    def _process_documents(self, documents: List[Document]) -> List[Document]:
        """Process and chunk documents"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.config.CHUNK_SIZE,
            chunk_overlap=self.config.CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", ". ", "! ", "? ", " ", ""],
            keep_separator=True
        )
        
        split_docs = text_splitter.split_documents(documents)
        
        # Add chunk metadata
        for i, doc in enumerate(split_docs):
            doc.metadata.update({
                "chunk_id": i,
                "chunk_total": len(split_docs),
                "char_count": len(doc.page_content),
                "processed_time": datetime.now().isoformat()
            })
        
        # Build category index
        self._build_category_index(split_docs)
        
        return split_docs
    
    def _build_category_index(self, documents: List[Document]):
        """Build index for quick category-based filtering"""
        self.category_index = {}
        
        for doc in documents:
            category = doc.metadata.get("category", "General Information")
            if category not in self.category_index:
                self.category_index[category] = []
            self.category_index[category].append(doc.metadata.get("chunk_id"))
    
    def _build_vector_index(self, documents: List[Document]):
        """Build FAISS vector index"""
        logger.info("Building FAISS vector index...")
        
        self.vector_store = FAISS.from_documents(
            documents, 
            self.embeddings
        )
        
        # Test the index
        test_query = "government services"
        test_results = self.vector_store.similarity_search(test_query, k=1)
        
        if test_results:
            logger.info("Vector index built successfully")
        else:
            logger.warning("Vector index built but test query returned no results")
    
    def _save_index(self):
        """Save FAISS index and metadata"""
        if self.vector_store:
            # Save FAISS index
            self.vector_store.save_local(str(self.config.VECTOR_STORE_PATH))
            
            # Save documents metadata
            metadata = {
                "documents": self.documents,
                "category_index": self.category_index,
                "config": self.config.to_dict(),
                "save_time": datetime.now().isoformat()
            }
            
            with open(self.config.DOCUMENTS_CACHE_PATH, "wb") as f:
                pickle.dump(metadata, f)
            
            logger.info(f"Index saved to {self.config.VECTOR_STORE_PATH}")
    
    def _load_existing_index(self) -> bool:
        """Load existing FAISS index if available"""
        try:
            index_dir = self.config.VECTOR_STORE_PATH.parent
            
            # Check if index files exist
            if not (index_dir / "index.faiss").exists():
                return False
            
            # Load FAISS index
            self.vector_store = FAISS.load_local(
                str(self.config.VECTOR_STORE_PATH),
                self.embeddings,
                allow_dangerous_deserialization=True
            )
            
            # Load metadata
            if self.config.DOCUMENTS_CACHE_PATH.exists():
                with open(self.config.DOCUMENTS_CACHE_PATH, "rb") as f:
                    metadata = pickle.load(f)
                    self.documents = metadata.get("documents", [])
                    self.category_index = metadata.get("category_index", {})
            
            logger.info("Loaded existing vector index")
            return True
            
        except Exception as e:
            logger.warning(f"Failed to load existing index: {str(e)}")
            return False
    
    def retrieve(self, query: str, category: str = "General", k: int = None) -> List[str]:
        """
        Retrieve relevant documents with category filtering
        
        Args:
            query: User query
            category: Service category
            k: Number of documents to retrieve
            
        Returns:
            List of relevant document contents
        """
        start_time = datetime.now()
        self.retrieval_stats["total_queries"] += 1
        
        # Use default k if not specified
        if k is None:
            k = self.config.RETRIEVAL_COUNT
        
        # Check cache first
        cache_key = f"{query}_{category}_{k}"
        if self.config.ENABLE_CACHING and cache_key in self.query_cache:
            self.retrieval_stats["cache_hits"] += 1
            return self.query_cache[cache_key]
        
        self.retrieval_stats["cache_misses"] += 1
        
        try:
            # Ensure vector store is loaded
            if not self.vector_store:
                if not self._load_existing_index():
                    self.load_documents()
            
            # Enhance query with category context
            enhanced_query = self._enhance_query(query, category)
            
            # Perform similarity search
            docs = self.vector_store.similarity_search_with_score(
                enhanced_query, 
                k=k * 2  # Retrieve more for filtering
            )
            
            # Filter and rank by category relevance
            filtered_docs = self._filter_by_category(docs, category, k)
            
            # Extract content
            results = [doc.page_content for doc, score in filtered_docs]
            
            # Update cache
            if self.config.ENABLE_CACHING and len(self.query_cache) < self.max_cache_size:
                self.query_cache[cache_key] = results
            
            # Update performance stats
            retrieval_time = (datetime.now() - start_time).total_seconds()
            self._update_stats(retrieval_time)
            
            return results
            
        except Exception as e:
            logger.error(f"Retrieval error: {str(e)}")
            return []
    
    def _enhance_query(self, query: str, category: str) -> str:
        """Enhance query with category-specific context"""
        category_keywords = {
            "Visa & Residency": ["visa", "residency", "emirates id", "passport", "ICA"],
            "Traffic & Vehicles": ["traffic", "fine", "vehicle", "license", "police"],
            "Business Licensing": ["business", "license", "company", "DED", "trade"],
            "Utilities": ["dewa", "addc", "electricity", "water", "bill"],
            "General Information": ["government", "service", "uae", "information"]
        }
        
        keywords = category_keywords.get(category, [])
        if keywords:
            return f"{query} {' '.join(keywords)}"
        
        return query
    
    def _filter_by_category(self, docs_with_scores: List[Tuple[Document, float]], 
                           category: str, k: int) -> List[Tuple[Document, float]]:
        """Filter and rank documents by category relevance"""
        if not docs_with_scores:
            return []
        
        # Separate by category match
        category_docs = []
        other_docs = []
        
        for doc, score in docs_with_scores:
            doc_category = doc.metadata.get("category", "").lower()
            query_category = category.lower()
            
            # Check for category match
            if query_category in doc_category or doc_category in query_category:
                # Boost score for category matches
                adjusted_score = score * 1.2
                category_docs.append((doc, adjusted_score))
            else:
                # Check content for category keywords
                content_lower = doc.page_content.lower()
                if any(keyword in content_lower for keyword in category.lower().split()):
                    adjusted_score = score * 1.1
                    category_docs.append((doc, adjusted_score))
                else:
                    other_docs.append((doc, score))
        
        # Sort by score (lower is better for FAISS)
        category_docs.sort(key=lambda x: x[1])
        other_docs.sort(key=lambda x: x[1])
        
        # Combine: category matches first, then others
        combined = category_docs[:k] + other_docs[:k - len(category_docs)]
        
        return combined[:k]
    
    def _update_stats(self, retrieval_time: float):
        """Update retrieval performance statistics"""
        current_avg = self.retrieval_stats["avg_retrieval_time"]
        total_queries = self.retrieval_stats["total_queries"]
        
        # Update moving average
        self.retrieval_stats["avg_retrieval_time"] = (
            (current_avg * (total_queries - 1) + retrieval_time) / total_queries
        )
    
    def get_document_count(self) -> Dict[str, Any]:
        """Get detailed statistics about loaded documents"""
        if not self.documents:
            return {"total": 0, "by_category": {}}
        
        categories = {}
        total_chars = 0
        
        for doc in self.documents:
            cat = doc.metadata.get("category", "Unknown")
            categories[cat] = categories.get(cat, 0) + 1
            total_chars += len(doc.page_content)
        
        return {
            "total": len(self.documents),
            "by_category": categories,
            "total_characters": total_chars,
            "avg_chars_per_doc": total_chars // len(self.documents) if self.documents else 0,
            "retrieval_stats": self.retrieval_stats,
            "cache_size": len(self.query_cache)
        }
    
    def search_by_category(self, category: str, query: str = "", limit: int = 5) -> List[str]:
        """Search documents within a specific category"""
        if category not in self.category_index:
            return []
        
        # Get document indices for this category
        doc_indices = self.category_index.get(category, [])
        
        # Filter documents by index
        category_docs = []
        for doc in self.documents:
            if doc.metadata.get("chunk_id") in doc_indices:
                category_docs.append(doc)
        
        # If query provided, do simple keyword search within category
        if query:
            query_lower = query.lower()
            results = []
            for doc in category_docs:
                if query_lower in doc.page_content.lower():
                    results.append(doc.page_content)
                    if len(results) >= limit:
                        break
            return results
        
        # Return all category documents (up to limit)
        return [doc.page_content for doc in category_docs[:limit]]
    
    def clear_cache(self):
        """Clear query cache"""
        self.query_cache.clear()
        logger.info("Query cache cleared")