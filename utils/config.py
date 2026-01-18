"""
Configuration Management for UAE Smart Government AI Assistant
Enterprise-grade configuration with UAE Government UI Standards
"""

import os
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, Any, List
import yaml

@dataclass
class SystemConfig:
    """Main configuration class for the AI Assistant"""
    
    # ==================== SYSTEM INFORMATION ====================
    VERSION: str = "2.0.0"
    PROJECT_NAME: str = "UAE Smart Government AI Assistant"
    GOVERNMENT_ENTITY: str = "Government of the United Arab Emirates"
    
    # ==================== UAE GOVERNMENT BRANDING ====================
    
    # Official UAE Colors (Federal Government Standards)
    UAE_COLORS: Dict[str, str] = None
    
    # Ministry/Authority Branding
    GOVERNMENT_BRANDING: Dict[str, Dict] = None
    
    # Service Categories with Official Icons
    SERVICE_CATEGORIES: Dict[str, Dict] = None
    
    # ==================== PATH CONFIGURATION ====================
    BASE_DIR: Path = Path(__file__).parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    DOCS_DIR: Path = DATA_DIR / "government_docs"
    MODELS_DIR: Path = BASE_DIR / "models"
    VECTOR_STORE_PATH: Path = MODELS_DIR / "faiss_index"
    DOCUMENTS_CACHE_PATH: Path = MODELS_DIR / "documents.pkl"
    
    # ==================== AI MODEL CONFIGURATION ====================
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    MODEL_NAME: str = "llama3"
    MODEL_TEMPERATURE: float = 0.3
    MODEL_MAX_TOKENS: int = 500
    
    # ==================== RAG CONFIGURATION ====================
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    RETRIEVAL_COUNT: int = 5
    SIMILARITY_THRESHOLD: float = 0.7
    
    # ==================== INTENT CLASSIFICATION ====================
    CONFIDENCE_THRESHOLD: float = 0.3
    MIN_QUERY_LENGTH: int = 3
    
    # ==================== UI CONFIGURATION ====================
    MAX_MESSAGES: int = 50
    MAX_SOURCES_DISPLAY: int = 3
    AUTO_REFRESH_INTERVAL: int = 300  # seconds
    
    # ==================== PERFORMANCE SETTINGS ====================
    ENABLE_CACHING: bool = True
    CACHE_TTL: int = 3600  # 1 hour
    ENABLE_LOGGING: bool = True
    LOG_LEVEL: str = "INFO"
    
    # ==================== UAE GOVERNMENT SERVICE SETTINGS ====================
    OFFICE_HOURS: Dict[str, str] = None
    EMERGENCY_CONTACTS: Dict[str, str] = None
    SERVICE_LEVELS: Dict[str, Dict] = None
    
    def __post_init__(self):
        """Initialize configuration with UAE Government standards"""
        self._create_directories()
        self._initialize_uae_branding()
        self._load_government_settings()
        self._validate_config()
    
    def _create_directories(self):
        """Create necessary directories if they don't exist"""
        directories = [
            self.DATA_DIR,
            self.DOCS_DIR,
            self.MODELS_DIR,
            self.MODELS_DIR / "embeddings"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    def _initialize_uae_branding(self):
        """Initialize UAE Government branding standards"""
        
        # Official UAE Colors (Federal Government Digital Standards)
        self.UAE_COLORS = {
            "primary": "#CE1126",      # UAE Red
            "secondary": "#00732F",    # UAE Green
            "accent": "#FFD700",       # Gold (Premium Services)
            "warning": "#FF6B35",      # Orange (Warning/Alert)
            "success": "#28A745",      # Success Green
            "info": "#17A2B8",         # Information Blue
            "dark": "#212529",         # Dark Gray
            "light": "#F8F9FA",        # Light Gray
            "white": "#FFFFFF",
            "black": "#000000",
            "uae_red_light": "#F8D7DA",
            "uae_green_light": "#D4EDDA"
        }
        
        # UAE Government Entity Branding
        self.GOVERNMENT_BRANDING = {
            "federal": {
                "name": "Government of the United Arab Emirates",
                "short_name": "UAE Government",
                "website": "https://u.ae",
                "logo": "🇦🇪",  # Placeholder for actual logo
                "slogan": "Digital Government. Smart Services."
            },
            "dubai": {
                "name": "Government of Dubai",
                "short_name": "Dubai Government",
                "website": "https://www.dubai.ae",
                "logo": "🏙️",
                "slogan": "Smart Dubai. Happy People."
            },
            "abudhabi": {
                "name": "Government of Abu Dhabi",
                "short_name": "Abu Dhabi Government",
                "website": "https://www.abudhabi.ae",
                "logo": "🏛️",
                "slogan": "Abu Dhabi. Tomorrow's Vision Today."
            }
        }
        
        # Professional Service Categories with Ministry Icons
        self.SERVICE_CATEGORIES = {
            "visa_residency": {
                "display_name": "Visa & Residency",
                "ministry": "Federal Authority for Identity and Citizenship (ICA)",
                "icon": "🏠",
                "emoji": "🛂",
                "color": self.UAE_COLORS["primary"],
                "description": "Emirates ID, visas, residency permits, passport services",
                "keywords": ["visa", "residency", "emirates id", "passport", "ICA"],
                "authority_level": "Federal",
                "service_code": "ICA-001"
            },
            "traffic_vehicles": {
                "display_name": "Traffic & Vehicles",
                "ministry": "Ministry of Interior / Local Police",
                "icon": "🚗",
                "emoji": "🚦",
                "color": self.UAE_COLORS["secondary"],
                "description": "Traffic fines, vehicle registration, driving licenses",
                "keywords": ["traffic", "fine", "vehicle", "license", "police"],
                "authority_level": "Federal/Local",
                "service_code": "MOI-002"
            },
            "business_licensing": {
                "display_name": "Business & Licensing",
                "ministry": "Department of Economic Development (DED)",
                "icon": "🏢",
                "emoji": "📋",
                "color": self.UAE_COLORS["accent"],
                "description": "Company registration, trade licenses, commercial permits",
                "keywords": ["business", "license", "company", "trade", "DED"],
                "authority_level": "Local",
                "service_code": "DED-003"
            },
            "utilities": {
                "display_name": "Utilities & Housing",
                "ministry": "DEWA / ADDC / SEWA / FEWA",
                "icon": "💡",
                "emoji": "🏠",
                "color": self.UAE_COLORS["info"],
                "description": "Electricity, water, housing services, municipality",
                "keywords": ["dewa", "addc", "electricity", "water", "housing"],
                "authority_level": "Local",
                "service_code": "UTL-004"
            },
            "general": {
                "display_name": "Government Services",
                "ministry": "UAE Government Portal",
                "icon": "🏛️",
                "emoji": "🇦🇪",
                "color": self.UAE_COLORS["dark"],
                "description": "General government information and public services",
                "keywords": ["government", "service", "information", "public"],
                "authority_level": "Federal",
                "service_code": "GEN-000"
            }
        }
    
    def _load_government_settings(self):
        """Load UAE Government operational settings"""
        
        # UAE Government Office Hours (Official Standards)
        self.OFFICE_HOURS = {
            "federal": "7:30 AM - 3:30 PM (Sunday to Thursday)",
            "dubai": "7:30 AM - 2:30 PM (Sunday to Thursday)",
            "abudhabi": "7:30 AM - 3:30 PM (Sunday to Thursday)",
            "emergency": "24/7",
            "call_centers": "7:00 AM - 8:00 PM (7 days a week)",
            "online_services": "24/7"
        }
        
        # Emergency and Essential Contacts (Official Numbers)
        self.EMERGENCY_CONTACTS = {
            "police": {"number": "999", "type": "emergency", "service": "Police"},
            "ambulance": {"number": "998", "type": "emergency", "service": "Ambulance"},
            "civil_defense": {"number": "997", "type": "emergency", "service": "Fire"},
            "coast_guard": {"number": "996", "type": "emergency", "service": "Coast Guard"},
            "electricity_emergency": {"number": "991", "type": "utility", "service": "DEWA/ADDC"},
            "dubai_police": {"number": "901", "type": "non-emergency", "service": "Dubai Police"},
            "abu_dhabi_police": {"number": "800-3333", "type": "non-emergency", "service": "Abu Dhabi Police"},
            "ica_contact": {"number": "600-522-222", "type": "service", "service": "ICA"},
            "ded_dubai": {"number": "600-555-555", "type": "service", "service": "DED Dubai"},
            "uae_government": {"number": "800-555", "type": "general", "service": "UAE Government"}
        }
        
        # Service Level Standards
        self.SERVICE_LEVELS = {
            "standard": {
                "name": "Standard Service",
                "processing_time": "24-48 hours",
                "icon": "⏱️",
                "description": "Regular processing within official timeframe"
            },
            "express": {
                "name": "Express Service",
                "processing_time": "4-8 hours",
                "icon": "⚡",
                "description": "Priority processing with additional fee",
                "fee_additional": "AED 100-500"
            },
            "premium": {
                "name": "Premium Service",
                "processing_time": "1-2 hours",
                "icon": "💎",
                "description": "Immediate processing with premium support",
                "fee_additional": "AED 500-1000"
            }
        }
    
    def _validate_config(self):
        """Validate configuration values"""
        if not self.DOCS_DIR.exists():
            print(f"⚠️ Warning: Documents directory not found: {self.DOCS_DIR}")
            print("Creating empty directory...")
            self.DOCS_DIR.mkdir(parents=True, exist_ok=True)
        
        if not 0 <= self.MODEL_TEMPERATURE <= 1:
            raise ValueError("Temperature must be between 0 and 1")
        
        if not 0 <= self.SIMILARITY_THRESHOLD <= 1:
            raise ValueError("Similarity threshold must be between 0 and 1")
        
        if self.CHUNK_SIZE < 100:
            raise ValueError("Chunk size must be at least 100 characters")
    
    def get_contact_info(self, service_type: str = None) -> Dict[str, Any]:
        """Get professional contact information for specific service type"""
        
        contacts = {
            "visa_residency": {
                "authority": "Federal Authority for Identity and Citizenship (ICA)",
                "phone": "600-522-222",
                "website": "https://ica.gov.ae",
                "email": "info@ica.gov.ae",
                "app": "ICA UAE Smart App",
                "hours": self.OFFICE_HOURS["federal"],
                "service_centers": "All typing centers nationwide",
                "verification_level": "Level 4 (Highest)"
            },
            "traffic_vehicles": {
                "authority": "Ministry of Interior / Local Police",
                "phone_dubai": "901",
                "phone_abudhabi": "800-3333",
                "website_dubai": "https://www.dubaipolice.gov.ae",
                "website_abudhabi": "https://www.adpolice.gov.ae",
                "app_dubai": "Dubai Police App",
                "app_abudhabi": "Abu Dhabi Police App",
                "hours_emergency": "24/7",
                "hours_normal": self.OFFICE_HOURS["federal"],
                "verification_level": "Level 3"
            },
            "business_licensing": {
                "authority": "Department of Economic Development (DED)",
                "phone_dubai": "600-555-555",
                "phone_abudhabi": "800-555",
                "website_dubai": "https://www.ded.gov.ae",
                "website_abudhabi": "https://www.added.gov.ae",
                "app": "DubaiNow / Tamm",
                "hours": self.OFFICE_HOURS["dubai"],
                "service_centers": "All DED service centers",
                "verification_level": "Level 3"
            },
            "utilities": {
                "authority": "DEWA / ADDC / SEWA / FEWA",
                "phone_dewa": "991",
                "phone_addc": "800-2332",
                "website_dewa": "https://www.dewa.gov.ae",
                "website_addc": "https://www.addc.ae",
                "app_dewa": "DEWA Smart App",
                "app_addc": "ADDC App",
                "hours_emergency": "24/7",
                "hours_normal": "7:30 AM - 8:00 PM",
                "verification_level": "Level 2"
            },
            "general": {
                "authority": "UAE Government Contact Center",
                "phone": "800-555",
                "website": "https://u.ae",
                "app": "UAE PASS",
                "hours": self.OFFICE_HOURS["call_centers"],
                "service_centers": "All government service centers",
                "verification_level": "Level 1"
            }
        }
        
        if service_type and service_type in contacts:
            return contacts[service_type]
        
        return contacts["general"]
    
    def get_service_categories_ui(self) -> List[Dict]:
        """Get service categories formatted for UI display"""
        categories = []
        for cat_id, cat_data in self.SERVICE_CATEGORIES.items():
            categories.append({
                "id": cat_id,
                "name": cat_data["display_name"],
                "icon": cat_data["icon"],
                "emoji": cat_data["emoji"],
                "color": cat_data["color"],
                "ministry": cat_data["ministry"],
                "code": cat_data.get("service_code", ""),
                "authority": cat_data.get("authority_level", ""),
                "description": cat_data.get("description", "")
            })
        return categories
    
    def get_uae_css_variables(self) -> str:
        """Generate CSS variables for UAE Government colors"""
        css_vars = ":root {\n"
        for name, color in self.UAE_COLORS.items():
            css_vars += f"  --uae-{name.replace('_', '-')}: {color};\n"
        css_vars += "}"
        return css_vars
    
    def get_emergency_contacts_formatted(self) -> List[Dict]:
        """Get emergency contacts formatted for display"""
        contacts = []
        for key, info in self.EMERGENCY_CONTACTS.items():
            contacts.append({
                "service": info["service"],
                "number": info["number"],
                "type": info["type"],
                "icon": self._get_contact_icon(info["type"])
            })
        return contacts
    
    def _get_contact_icon(self, contact_type: str) -> str:
        """Get appropriate icon for contact type"""
        icons = {
            "emergency": "🚨",
            "utility": "⚡",
            "non-emergency": "📞",
            "service": "🏢",
            "general": "ℹ️"
        }
        return icons.get(contact_type, "📞")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary"""
        return {
            "version": self.VERSION,
            "project_name": self.PROJECT_NAME,
            "government_entity": self.GOVERNMENT_ENTITY,
            "paths": {
                "data_dir": str(self.DATA_DIR),
                "docs_dir": str(self.DOCS_DIR),
                "models_dir": str(self.MODELS_DIR)
            },
            "branding": {
                "colors": self.UAE_COLORS,
                "entity": self.GOVERNMENT_BRANDING["federal"]
            },
            "ai_config": {
                "embedding_model": self.EMBEDDING_MODEL,
                "llm_model": self.MODEL_NAME,
                "temperature": self.MODEL_TEMPERATURE
            },
            "service_categories": len(self.SERVICE_CATEGORIES),
            "emergency_contacts": len(self.EMERGENCY_CONTACTS)
        }
    
    def save_to_file(self, filepath: Path = None):
        """Save configuration to YAML file"""
        if filepath is None:
            filepath = self.BASE_DIR / "config.yaml"
        
        config_dict = self.to_dict()
        
        with open(filepath, 'w') as f:
            yaml.dump(config_dict, f, default_flow_style=False)
    
    @classmethod
    def load_from_file(cls, filepath: Path):
        """Load configuration from YAML file"""
        with open(filepath, 'r') as f:
            config_dict = yaml.safe_load(f)
        
        # Create new instance
        config = cls()
        
        # Update fields from dictionary
        if config_dict:
            if "ai_config" in config_dict:
                ai_config = config_dict["ai_config"]
                if "embedding_model" in ai_config:
                    config.EMBEDDING_MODEL = ai_config["embedding_model"]
                if "llm_model" in ai_config:
                    config.MODEL_NAME = ai_config["llm_model"]
            
            if "service_categories" in config_dict:
                # Handle service categories update if needed
                pass
        
        return config