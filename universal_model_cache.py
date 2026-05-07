"""
Universal Model Caching System for MegaAI
Provides global caching for all 9 models across all tools
"""

import os
import pickle
import joblib
import hashlib
import threading
from functools import wraps
from datetime import datetime, timedelta
import numpy as np

class UniversalModelCache:
    def __init__(self, cache_dir=None, max_size_mb=2000):
        self.cache_dir = cache_dir or os.path.join(os.getcwd(), '.model_cache')
        self.max_size_bytes = max_size_mb * 1024 * 1024
        self.cache_lock = threading.Lock()
        self.cache_metadata = {}
        self._initialize_cache()
    
    def _initialize_cache(self):
        """Initialize cache directory structure"""
        os.makedirs(self.cache_dir, exist_ok=True)
        
        # Create subdirectories for each tool category
        categories = ['health', 'spam_detection', 'resume_screening', 'nlp']
        for category in categories:
            cat_dir = os.path.join(self.cache_dir, category)
            os.makedirs(cat_dir, exist_ok=True)
        
        # Load existing cache metadata
        self._load_cache_metadata()
    
    def _load_cache_metadata(self):
        """Load cache metadata from file"""
        metadata_file = os.path.join(self.cache_dir, 'cache_metadata.pkl')
        if os.path.exists(metadata_file):
            try:
                with open(metadata_file, 'rb') as f:
                    self.cache_metadata = pickle.load(f)
            except:
                self.cache_metadata = {}
    
    def _save_cache_metadata(self):
        """Save cache metadata to file"""
        metadata_file = os.path.join(self.cache_dir, 'cache_metadata.pkl')
        try:
            with open(metadata_file, 'wb') as f:
                pickle.dump(self.cache_metadata, f)
        except Exception as e:
            print(f"Warning: Could not save cache metadata: {e}")
    
    def _get_cache_key(self, model_path, input_data=None):
        """Generate unique cache key for model + input combination"""
        key_string = model_path
        if input_data is not None:
            # For numpy arrays, use a hash of the data
            if isinstance(input_data, np.ndarray):
                key_string += hashlib.md5(input_data.tobytes()).hexdigest()
            else:
                key_string += str(input_data)
        
        return hashlib.md5(key_string.encode()).hexdigest()
    
    def _get_cache_path(self, cache_key, category):
        """Get file path for cached item"""
        return os.path.join(self.cache_dir, category, f"{cache_key}.pkl")
    
    def cache_model_predictions(self, category, ttl_hours=1):
        """Decorator for caching model predictions"""
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                # Extract model path and input data from arguments
                model_path = kwargs.get('model_path') or (args[0] if args else None)
                input_data = kwargs.get('input_data') or (args[1] if len(args) > 1 else None)
                
                if not model_path:
                    return func(*args, **kwargs)
                
                # Generate cache key
                cache_key = self._get_cache_key(model_path, input_data)
                cache_path = self._get_cache_path(cache_key, category)
                
                # Check if cached result exists and is valid
                if self._is_cache_valid(cache_path, ttl_hours):
                    try:
                        with open(cache_path, 'rb') as f:
                            cached_result = pickle.load(f)
                        print(f"Cache hit for {os.path.basename(model_path)}")
                        return cached_result
                    except Exception as e:
                        print(f"Cache read error: {e}")
                
                # Execute function and cache result
                result = func(*args, **kwargs)
                
                # Cache the result
                try:
                    with self.cache_lock:
                        with open(cache_path, 'wb') as f:
                            pickle.dump(result, f)
                        
                        # Update metadata
                        self.cache_metadata[cache_key] = {
                            'timestamp': datetime.now().isoformat(),
                            'model_path': model_path,
                            'category': category,
                            'file_size': os.path.getsize(cache_path)
                        }
                        self._save_cache_metadata()
                        self._manage_cache_size()
                        
                    print(f"Cache saved for {os.path.basename(model_path)}")
                except Exception as e:
                    print(f"Cache save error: {e}")
                
                return result
            return wrapper
        return decorator
    
    def _is_cache_valid(self, cache_path, ttl_hours):
        """Check if cached file exists and is within TTL"""
        if not os.path.exists(cache_path):
            return False
        
        # Check file age
        file_age = datetime.now() - datetime.fromtimestamp(os.path.getmtime(cache_path))
        if file_age > timedelta(hours=ttl_hours):
            return False
        
        return True
    
    def _manage_cache_size(self):
        """Manage cache size to stay within limits"""
        total_size = sum(meta.get('file_size', 0) for meta in self.cache_metadata.values())
        
        if total_size > self.max_size_bytes:
            # Remove oldest entries
            sorted_entries = sorted(
                self.cache_metadata.items(),
                key=lambda x: x[1].get('timestamp', '')
            )
            
            for cache_key, metadata in sorted_entries:
                if total_size <= self.max_size_bytes:
                    break
                
                cache_path = self._get_cache_path(cache_key, metadata.get('category', 'health'))
                if os.path.exists(cache_path):
                    file_size = os.path.getsize(cache_path)
                    os.remove(cache_path)
                    total_size -= file_size
                    del self.cache_metadata[cache_key]
            
            self._save_cache_metadata()
    
    def get_cache_stats(self):
        """Get cache statistics"""
        total_files = len(self.cache_metadata)
        total_size = sum(meta.get('file_size', 0) for meta in self.cache_metadata.values())
        categories = {}
        
        for meta in self.cache_metadata.values():
            cat = meta.get('category', 'unknown')
            categories[cat] = categories.get(cat, 0) + 1
        
        return {
            'total_files': total_files,
            'total_size_mb': total_size / (1024 * 1024),
            'max_size_mb': self.max_size_bytes / (1024 * 1024),
            'categories': categories
        }
    
    def clear_cache(self, category=None):
        """Clear cache for specific category or all cache"""
        with self.cache_lock:
            keys_to_remove = []
            
            for cache_key, metadata in self.cache_metadata.items():
                if category is None or metadata.get('category') == category:
                    cache_path = self._get_cache_path(cache_key, metadata.get('category', 'health'))
                    if os.path.exists(cache_path):
                        os.remove(cache_path)
                    keys_to_remove.append(cache_key)
            
            for key in keys_to_remove:
                del self.cache_metadata[key]
            
            self._save_cache_metadata()
    
    def preload_models(self, model_paths, category):
        """Preload models into cache"""
        print(f"Preloading models for {category}...")
        for model_path in model_paths:
            if os.path.exists(model_path):
                try:
                    # Load and cache the model
                    if model_path.endswith('.pkl'):
                        with open(model_path, 'rb') as f:
                            model = pickle.load(f)
                    elif model_path.endswith('.sav'):
                        model = joblib.load(model_path)
                    elif model_path.endswith('.h5'):
                        from tensorflow.keras.models import load_model
                        model = load_model(model_path, compile=False)
                    else:
                        continue
                    
                    # Cache the loaded model
                    cache_key = self._get_cache_key(model_path)
                    cache_path = self._get_cache_path(cache_key, category)
                    
                    with open(cache_path, 'wb') as f:
                        pickle.dump(model, f)
                    
                    self.cache_metadata[cache_key] = {
                        'timestamp': datetime.now().isoformat(),
                        'model_path': model_path,
                        'category': category,
                        'file_size': os.path.getsize(cache_path)
                    }
                    
                    print(f"  ✓ Preloaded: {os.path.basename(model_path)}")
                    
                except Exception as e:
                    print(f"  ✗ Failed to preload {os.path.basename(model_path)}: {e}")
        
        self._save_cache_metadata()
        print("Preloading complete!")

# Global cache instance
global_cache = UniversalModelCache()

# Convenience decorators for each category
def cache_health_predictions(ttl_hours=2):
    return global_cache.cache_model_predictions('health', ttl_hours)

def cache_spam_predictions(ttl_hours=6):
    return global_cache.cache_model_predictions('spam_detection', ttl_hours)

def cache_resume_predictions(ttl_hours=4):
    return global_cache.cache_model_predictions('resume_screening', ttl_hours)

def cache_nlp_predictions(ttl_hours=3):
    return global_cache.cache_model_predictions('nlp', ttl_hours)

# Usage example:
"""
@cache_health_predictions(ttl_hours=2)
def predict_diabetes(model_path, input_data):
    # Load model and make prediction
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model.predict(input_data)

# Preload all health models
health_models = [
    'AI Health assitant/saved_models/diabetes_model.sav',
    'AI Health assitant/saved_models/heart_disease_model.sav',
    # ... other models
]
global_cache.preload_models(health_models, 'health')
"""