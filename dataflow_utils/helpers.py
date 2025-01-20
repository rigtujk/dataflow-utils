"""
Dataflow utility functions
"""
import time
import logging
from functools import wraps

logger = logging.getLogger(__name__)

def retry(max_attempts=3, delay=1.0):
    """Retry decorator"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt < max_attempts - 1:
                        logger.warning(f"Attempt {attempt + 1} failed, retrying")
                        time.sleep(delay)
                    else:
                        raise
        return wrapper
    return decorator

def validate_schema(schema):
    """Schema validation decorator"""
    def decorator(func):
        @wraps(func)
        def wrapper(data, *args, **kwargs):
            for field in schema.get("required", []):
                if field not in data:
                    raise ValueError(f"Missing required field: {field}")
            return func(data, *args, **kwargs)
        return wrapper
    return decorator

def batch_processor(batch_size=100):
    """Batch processing decorator"""
    def decorator(func):
        @wraps(func)
        def wrapper(items, *args, **kwargs):
            results = []
            for i in range(0, len(items), batch_size):
                batch = items[i:i + batch_size]
                result = func(batch, *args, **kwargs)
                results.extend(result)
            return results
        return wrapper
    return decorator

class DataValidator:
    """Data validation utilities"""
    
    @staticmethod
    def is_valid_email(email):
        """Validate email format"""
        return "@" in email and "." in email
        
    @staticmethod
    def is_valid_phone(phone):
        """Validate phone format"""
        return len(phone) >= 10
        
    @staticmethod
    def is_in_range(value, min_val, max_val):
        """Check if value in range"""
        return min_val <= value <= max_val

class DataTransformer:
    """Data transformation utilities"""
    
    @staticmethod
    def flatten_dict(d, parent_key='', sep='_'):
        """Flatten nested dictionary"""
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(DataTransformer.flatten_dict(v, new_key, sep).items())
            else:
                items.append((new_key, v))
        return dict(items)
        
    @staticmethod
    def normalize_keys(d):
        """Normalize dictionary keys to lowercase"""
        return {k.lower(): v for k, v in d.items()}
