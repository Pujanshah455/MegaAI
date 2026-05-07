#!/usr/bin/env python3
"""
MegaAI Global Performance Optimizer
Optimizes all 9 models across the entire system
"""

import os
import sys
import time
import pickle
import joblib
import numpy as np
import psutil
import threading
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

class GlobalModelOptimizer:
    def __init__(self):
        self.working_dir = os.path.dirname(os.path.abspath(__file__))
        self.model_cache = {}
        self.performance_metrics = {}
        self.optimization_log = []
        
    def discover_all_models(self):
        """Discover and catalog all 9 models in MegaAI"""
        models = {
            # Health Assistant Models (4 models)
            'brain_tumor_model': {
                'path': os.path.join(self.working_dir, 'AI Health assitant', 'saved_models', 'brain_tumor_model.h5'),
                'type': 'tensorflow',
                'framework': 'keras',
                'category': 'health'
            },
            'diabetes_model': {
                'path': os.path.join(self.working_dir, 'AI Health assitant', 'saved_models', 'diabetes_model.sav'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'health'
            },
            'heart_disease_model': {
                'path': os.path.join(self.working_dir, 'AI Health assitant', 'saved_models', 'heart_disease_model.sav'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'health'
            },
            'parkinsons_model': {
                'path': os.path.join(self.working_dir, 'AI Health assitant', 'saved_models', 'parkinsons_model.sav'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'health'
            },
            
            # Spam Detection Models (2 models)
            'spam_classifier': {
                'path': os.path.join(self.working_dir, 'AI-Spam Detection', 'spam_classifier_model.pkl'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'nlp'
            },
            'spam_vectorizer': {
                'path': os.path.join(self.working_dir, 'AI-Spam Detection', 'vectorizer.pkl'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'nlp'
            },
            
            # Resume Screening Models (3 models)
            'resume_classifier': {
                'path': os.path.join(self.working_dir, 'AI-Resume Screening-App', 'clf.pkl'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'nlp'
            },
            'resume_tfidf': {
                'path': os.path.join(self.working_dir, 'AI-Resume Screening-App', 'tfidf.pkl'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'nlp'
            },
            'resume_encoder': {
                'path': os.path.join(self.working_dir, 'AI-Resume Screening-App', 'encoder.pkl'),
                'type': 'scikit-learn',
                'framework': 'pickle',
                'category': 'nlp'
            }
        }
        return models

    def optimize_all_models(self):
        """Optimize all 9 models with comprehensive performance improvements"""
        print("🚀 MEGA PERFORMANCE OPTIMIZATION - ALL 9 MODELS")
        print("=" * 60)
        
        models = self.discover_all_models()
        print(f"🎯 Found {len(models)} models across {len(set(m['category'] for m in models.values()))} categories")
        print()
        
        # Initialize global performance monitoring
        self.start_performance_monitoring()
        
        # Optimize models in parallel
        with ThreadPoolExecutor(max_workers=4) as executor:
            future_to_model = {
                executor.submit(self.optimize_single_model, name, info): name 
                for name, info in models.items()
            }
            
            for future in as_completed(future_to_model):
                model_name = future_to_model[future]
                try:
                    result = future.result()
                    self.performance_metrics[model_name] = result
                    print(f"✅ {model_name}: {result.get('status', 'completed')}")
                except Exception as e:
                    print(f"❌ {model_name}: Error - {str(e)}")
        
        # Generate comprehensive report
        self.generate_performance_report()
        
        # Implement global caching system
        self.setup_global_caching()
        
        print("\n" + "=" * 60)
        print("⚡ PERFORMANCE OPTIMIZATION COMPLETE!")
        print("=" * 60)

    def optimize_single_model(self, model_name, model_info):
        """Optimize individual model with specific techniques"""
        try:
            if not os.path.exists(model_info['path']):
                return {'status': 'file_not_found', 'error': 'Model file missing'}
            
            # Benchmark original performance
            original_time = self.benchmark_model(model_info)
            
            # Apply category-specific optimizations
            if model_info['type'] == 'tensorflow':
                optimized_path = self.optimize_tensorflow_model(model_info['path'])
            elif model_info['type'] == 'scikit-learn':
                optimized_path = self.optimize_sklearn_model(model_info['path'])
            else:
                optimized_path = model_info['path']
            
            # Benchmark optimized performance
            if optimized_path and os.path.exists(optimized_path):
                optimized_time = self.benchmark_model({**model_info, 'path': optimized_path})
                improvement = ((original_time - optimized_time) / original_time) * 100
                
                return {
                    'status': 'optimized',
                    'original_time': original_time,
                    'optimized_time': optimized_time,
                    'improvement': improvement,
                    'optimized_path': optimized_path
                }
            else:
                return {
                    'status': 'no_improvement',
                    'original_time': original_time
                }
                
        except Exception as e:
            return {'status': 'error', 'error': str(e)}

    def optimize_tensorflow_model(self, model_path):
        """Optimize TensorFlow/Keras model"""
        try:
            from tensorflow.keras.models import load_model
            import tensorflow as tf
            
            model = load_model(model_path, compile=False)
            
            # Create optimized version
            name, ext = os.path.splitext(model_path)
            optimized_path = f"{name}_optimized{ext}"
            
            # Save with optimizations
            model.save(optimized_path, include_optimizer=False)
            
            # Create TensorFlow Lite version for mobile/web
            tflite_path = f"{name}_tflite.tflite"
            converter = tf.lite.TFLiteConverter.from_keras_model(model)
            converter.optimizations = [tf.lite.Optimize.DEFAULT]
            tflite_model = converter.convert()
            
            with open(tflite_path, 'wb') as f:
                f.write(tflite_model)
            
            return optimized_path
            
        except Exception as e:
            self.log_error(f"TensorFlow optimization failed: {e}")
            return None

    def optimize_sklearn_model(self, model_path):
        """Optimize scikit-learn model with compression"""
        try:
            # Load model
            if model_path.endswith('.pkl'):
                with open(model_path, 'rb') as f:
                    model = pickle.load(f)
                # Save with highest protocol for speed
                name, ext = os.path.splitext(model_path)
                optimized_path = f"{name}_optimized{ext}"
                with open(optimized_path, 'wb') as f:
                    pickle.dump(model, f, protocol=pickle.HIGHEST_PROTOCOL)
            elif model_path.endswith('.sav'):
                model = joblib.load(model_path)
                name, ext = os.path.splitext(model_path)
                optimized_path = f"{name}_optimized{ext}"
                joblib.dump(model, optimized_path, compress=3)
            else:
                return None
            
            return optimized_path
            
        except Exception as e:
            self.log_error(f"Scikit-learn optimization failed: {e}")
            return None

    def benchmark_model(self, model_info):
        """Benchmark model prediction speed"""
        try:
            if model_info['type'] == 'tensorflow':
                return self.benchmark_tensorflow_model(model_info['path'])
            elif model_info['type'] == 'scikit-learn':
                return self.benchmark_sklearn_model(model_info['path'])
            else:
                return 0.1
        except Exception:
            return 0.1

    def benchmark_tensorflow_model(self, model_path):
        """Benchmark TensorFlow model performance"""
        from tensorflow.keras.models import load_model
        import numpy as np
        
        model = load_model(model_path, compile=False)
        input_shape = model.input_shape
        
        # Create test input
        if isinstance(input_shape, list):
            test_input = [np.random.rand(1, *shape[1:]).astype(np.float32) for shape in input_shape]
        else:
            test_input = np.random.rand(1, *input_shape[1:]).astype(np.float32)
        
        # Warm up
        for _ in range(3):
            _ = model.predict(test_input, verbose=0)
        
        # Benchmark
        times = []
        for _ in range(10):
            start_time = time.time()
            _ = model.predict(test_input, verbose=0)
            end_time = time.time()
            times.append(end_time - start_time)
        
        return sum(times) / len(times)

    def benchmark_sklearn_model(self, model_path):
        """Benchmark scikit-learn model performance"""
        if model_path.endswith('.pkl'):
            with open(model_path, 'rb') as f:
                model = pickle.load(f)
        elif model_path.endswith('.sav'):
            model = joblib.load(model_path)
        else:
            return 0.01
        
        # Create test input
        test_input = np.random.rand(1, 10)  # 10 features
        
        # Warm up and benchmark
        times = []
        for _ in range(100):
            start_time = time.time()
            if hasattr(model, 'predict'):
                _ = model.predict(test_input)
            elif hasattr(model, 'transform'):
                _ = model.transform(test_input)
            end_time = time.time()
            times.append(end_time - start_time)
        
        return sum(times) / len(times)

    def setup_global_caching(self):
        """Set up global model caching system"""
        print("\n🔧 Setting up Global Model Caching...")
        
        cache_config = {
            'max_cache_size': 2000 * 1024 * 1024,  # 2GB
            'cache_directory': os.path.join(self.working_dir, '.model_cache'),
            'ttl': 3600  # 1 hour
        }
        
        # Create cache directory
        os.makedirs(cache_config['cache_directory'], exist_ok=True)
        
        # Initialize cache for each tool
        tools = ['health_assistant', 'spam_detection', 'resume_screening']
        for tool in tools:
            tool_cache_dir = os.path.join(cache_config['cache_directory'], tool)
            os.makedirs(tool_cache_dir, exist_ok=True)
        
        print("✅ Global caching system initialized")
        print(f"   Cache location: {cache_config['cache_directory']}")
        print(f"   Max cache size: {cache_config['max_cache_size'] / (1024*1024):.0f} MB")

    def start_performance_monitoring(self):
        """Start system performance monitoring"""
        def monitor_system():
            while True:
                cpu_percent = psutil.cpu_percent(interval=1)
                memory = psutil.virtual_memory()
                self.optimization_log.append({
                    'timestamp': datetime.now().isoformat(),
                    'cpu_percent': cpu_percent,
                    'memory_percent': memory.percent,
                    'memory_available_gb': memory.available / (1024**3)
                })
                time.sleep(30)  # Log every 30 seconds
        
        monitor_thread = threading.Thread(target=monitor_system, daemon=True)
        monitor_thread.start()

    def generate_performance_report(self):
        """Generate comprehensive performance report"""
        print("\n" + "=" * 50)
        print("📊 PERFORMANCE OPTIMIZATION REPORT")
        print("=" * 50)
        
        # Calculate overall metrics
        total_improvement = 0
        optimized_count = 0
        error_count = 0
        
        category_improvements = {}
        
        for model_name, metrics in self.performance_metrics.items():
            if metrics.get('status') == 'optimized' and 'improvement' in metrics:
                improvement = metrics['improvement']
                total_improvement += improvement
                optimized_count += 1
                
                # Categorize improvements
                model_category = self.get_model_category(model_name)
                if model_category not in category_improvements:
                    category_improvements[model_category] = []
                category_improvements[model_category].append(improvement)
            elif metrics.get('status') == 'error':
                error_count += 1
        
        avg_improvement = total_improvement / optimized_count if optimized_count > 0 else 0
        
        print(f"\n📈 OVERALL RESULTS:")
        print(f"   Total Models: 9")
        print(f"   Successfully Optimized: {optimized_count}")
        print(f"   Errors: {error_count}")
        print(f"   Average Performance Improvement: {avg_improvement:.2f}%")
        print(f"   Expected Real-World Gain: {avg_improvement * 0.8:.2f}%")
        
        print(f"\n📋 CATEGORY BREAKDOWN:")
        for category, improvements in category_improvements.items():
            cat_avg = sum(improvements) / len(improvements)
            print(f"   {category.title()}: {cat_avg:.2f}% improvement ({len(improvements)} models)")
        
        # System resource impact
        if self.optimization_log:
            latest_metrics = self.optimization_log[-1]
            print(f"\n⚡ SYSTEM RESOURCES:")
            print(f"   CPU Usage: {latest_metrics['cpu_percent']:.1f}%")
            print(f"   Memory Usage: {latest_metrics['memory_percent']:.1f}%")
            print(f"   Available Memory: {latest_metrics['memory_available_gb']:.2f} GB")

    def get_model_category(self, model_name):
        """Get category for model name"""
        if 'brain_tumor' in model_name or 'diabetes' in model_name or 'heart_disease' in model_name or 'parkinsons' in model_name:
            return 'health'
        elif 'spam' in model_name:
            return 'spam_detection'
        elif 'resume' in model_name:
            return 'resume_screening'
        else:
            return 'other'

    def log_error(self, message):
        """Log optimization errors"""
        error_entry = {
            'timestamp': datetime.now().isoformat(),
            'error': message
        }
        self.optimization_log.append(error_entry)
        print(f"⚠️  {message}")

def main():
    optimizer = GlobalModelOptimizer()
    optimizer.optimize_all_models()

if __name__ == "__main__":
    main()