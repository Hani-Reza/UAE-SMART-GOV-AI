"""
UAE Smart Government AI Assistant - Utility Modules
Enterprise-grade AI components for government services
"""

from utils.config import SystemConfig
from utils.retriever import GovernmentRetriever
from utils.intents import IntentClassifier
from utils.prompts import ResponseGenerator

__version__ = "1.0.0"
__author__ = "UAE Government AI Team"
__description__ = "Enterprise AI components for government service automation"

__all__ = [
    'SystemConfig',
    'GovernmentRetriever', 
    'IntentClassifier',
    'ResponseGenerator'
]