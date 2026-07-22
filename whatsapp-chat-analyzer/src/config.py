"""
Configuration settings for WhatsApp Chat Analyzer.
Central place for all constants and settings.
"""

from datetime import datetime

# ==================== APP CONFIGURATION ====================

APP_TITLE = "WhatsApp Chat Analyzer"
APP_ICON = "📱"
APP_VERSION = "0.1.0"

# ==================== PARSING SETTINGS ====================

# Common date formats in WhatsApp exports
DATE_FORMATS = [
    "%d/%m/%y, %H:%M",      # Android common
    "%d/%m/%Y, %H:%M",      # Android with year
    "%Y-%m-%d, %H:%M",      # Alternative
    "%m/%d/%y, %I:%M %p",   # iOS 12-hour
]

# System messages to filter out
SYSTEM_MESSAGES = [
    "Messages and calls are end-to-end encrypted.",
    "joined using this group's invite link",
    "left",
    "added",
    "removed",
    "changed the subject",
    "changed this group's icon",
    "<Media omitted>",
    "This message was deleted",
]

# ==================== ANALYSIS SETTINGS ====================

# Stopwords for word analysis (we'll expand later)
STOPWORDS = {
    "the", "and", "to", "of", "a", "i", "is", "in", "that", "it",
    "you", "for", "on", "with", "as", "are", "was", "be", "this",
    "have", "at", "or", "from", "but", "not", "my", "me", "your", "will"
    "+234 ", "na", "dey", "go", "don", "we", "all", "so", "if", "no",
    "am", "just", "like", "get", "out", "up", "now", "one", "know", "what", "when", "how", "then", "them",
    "he", "she", "they", "their", "there", "here"
}

# Sentiment analysis thresholds
POSITIVE_THRESHOLD = 0.05
NEGATIVE_THRESHOLD = -0.05

# ==================== UI SETTINGS ====================

DEFAULT_DATE_RANGE_DAYS = 30
MAX_MESSAGES_TO_PREVIEW = 50

# ==================== HELPER FUNCTION ====================

def get_current_time():
    """Return current timestamp for logging."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")