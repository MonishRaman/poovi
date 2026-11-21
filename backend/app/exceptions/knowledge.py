class KnowledgeError(Exception):
    """Base exception for knowledge engine and service errors."""
    pass


class KnowledgeSearchError(KnowledgeError):
    """Raised when semantic vector search fails in the database."""
    pass


class DocumentNotFoundError(KnowledgeError):
    """Raised when a requested document does not exist or user has no access."""
    pass


class DocumentProcessingError(KnowledgeError):
    """Raised when document extraction, chunking, or embedding fails."""
    pass

