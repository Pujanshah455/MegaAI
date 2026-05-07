#!/usr/bin/env python3
"""
MegaAI Comprehensive Performance Dashboard
Monitors and displays performance metrics for all 9 models
"""

import os
import time
import psutil
import threading
import numpy as np
from datetime import datetime
from collections import defaultdict

class MegaPerformanceDashboard:
    def __init__(self):
        self.metrics = {
            'cpu_usage': [],
            'memory_usage': [],
            'model_performance': defaultdict(list),
            'prediction_times': defaultdict(list),
            'cache_hits': defaultdict(int),
            'cache_misses': defaultdict(int)
        }
        self.monitoring = False
        self.start_time = datetime.now()
        
    def start_monitoring(self):
        """Start comprehensive performance monitoring"""
        self.monitoring = True
        print("📊 MegaAI Performance Dashboard Started")
        print("=" * 50)
        
        # Start system monitoring
        system_thread = threading.Thread(target=self._monitor_system, daemon=True)
        system_thread.start()
        
        # Start model monitoring
        model_thread = threading.Thread(target=self._monitor_models, daemon=True)
        model_thread.start()
        
    def _monitor_system(self):
        """Monitor system resources"""
        while self.monitoring:
            try:
                # CPU and Memory
                cpu_percent = psutil.cpu_percent(interval=1)
                memory = psutil.virtual_memory()
                
                self.metrics['cpu_usage'].append({
                    'timestamp': datetime.now().isoformat(),
                    'value': cpu_percent
                })
                
                self.metrics['memory_usage'].append({
                    'timestamp': datetime.now().isoformat(),
                    'percent': memory.percent,
                    'used_gb': memory.used / (1024**3),
                    'available_gb': memory.available / (1024**3)
                })
                
                # Keep only recent data
                self._trim_metrics()
                time.sleep(5)
                
            except Exception as e:
                print(f"System monitoring error: {e}")
                time.sleep(10)
    
    def _monitor_models(self):
        """Monitor model performance"""
        while self.monitoring:
            try:
                # Simulate model performance monitoring
                self._update_model_metrics()
                time.sleep(30)  # Update every 30 seconds
            except Exception as e:
                print(f"Model monitoring error: {e}")
                time.sleep(60)
    
    def _update_model_metrics(self):
        """Update model-specific metrics"""
        # This would integrate with actual model usage in production
        models = [
            'brain_tumor_model', 'diabetes_model', 'heart_disease_model', 'parkinsons_model',
            'spam_classifier', 'spam_vectorizer',
            'resume_classifier', 'resume_tfidf', 'resume_encoder'
        ]
        
        for model in models:
            # Simulate performance data (in real implementation, this would come from actual usage)
            timestamp = datetime.now().isoformat()
            
            self.metrics['model_performance'][model].append({
                'timestamp': timestamp,
                'prediction_time_ms': np.random.normal(50, 15),  # Simulated prediction time
                'throughput': np.random.normal(20, 5),  # Predictions per second
                'memory_usage_mb': np.random.normal(100, 25)
            })
    
    def _trim_metrics(self):
        """Keep only recent metrics to prevent memory growth"""
        max_points = 100
        
        # Trim system metrics
        if len(self.metrics['cpu_usage']) > max_points:
            self.metrics['cpu_usage'] = self.metrics['cpu_usage'][-max_points:]
        
        if len(self.metrics['memory_usage']) > max_points:
            self.metrics['memory_usage'] = self.metrics['memory_usage'][-max_points:]
        
        # Trim model metrics
        for model in self.metrics['model_performance']:
            if len(self.metrics['model_performance'][model]) > max_points:
                self.metrics['model_performance'][model] = self.metrics['model_performance'][model][-max_points:]
    
    def log_prediction(self, model_name, prediction_time_ms, cache_hit=False):
        """Log a prediction event"""
        self.metrics['prediction_times'][model_name].append({
            'timestamp': datetime.now().isoformat(),
            'time_ms': prediction_time_ms
        })
        
        if cache_hit:
            self.metrics['cache_hits'][model_name] += 1
        else:
            self.metrics['cache_misses'][model_name] += 1
    
    def get_system_report(self):
        """Generate system performance report"""
        if not self.metrics['cpu_usage'] or not self.metrics['memory_usage']:
            return "No data available yet"
        
        # CPU metrics
        cpu_values = [m['value'] for m in self.metrics['cpu_usage'][-20:]]
        cpu_current = cpu_values[-1] if cpu_values else 0
        cpu_avg = sum(cpu_values) / len(cpu_values) if cpu_values else 0
        cpu_peak = max(cpu_values) if cpu_values else 0
        
        # Memory metrics
        memory_recent = self.metrics['memory_usage'][-20:]
        mem_percent = [m['percent'] for m in memory_recent]
        mem_used = [m['used_gb'] for m in memory_recent]
        
        mem_current_percent = mem_percent[-1] if mem_percent else 0
        mem_avg_percent = sum(mem_percent) / len(mem_percent) if mem_percent else 0
        mem_current_gb = mem_used[-1] if mem_used else 0
        
        return {
            'cpu': {
                'current': cpu_current,
                'average': cpu_avg,
                'peak': cpu_peak
            },
            'memory': {
                'current_percent': mem_current_percent,
                'average_percent': mem_avg_percent,
                'current_gb': mem_current_gb
            },
            'uptime': str(datetime.now() - self.start_time)
        }
    
    def get_model_performance_report(self):
        """Generate model performance report"""
        report = {}
        
        for model_name, metrics in self.metrics['model_performance'].items():
            if not metrics:
                continue
                
            recent_metrics = metrics[-10:]  # Last 10 measurements
            
            times = [m['prediction_time_ms'] for m in recent_metrics]
            throughput = [m['throughput'] for m in recent_metrics]
            memory = [m['memory_usage_mb'] for m in recent_metrics]
            
            report[model_name] = {
                'avg_prediction_time_ms': sum(times) / len(times) if times else 0,
                'min_prediction_time_ms': min(times) if times else 0,
                'max_prediction_time_ms': max(times) if times else 0,
                'avg_throughput': sum(throughput) / len(throughput) if throughput else 0,
                'avg_memory_mb': sum(memory) / len(memory) if memory else 0,
                'measurements': len(metrics)
            }
        
        return report
    
    def get_cache_efficiency_report(self):
        """Generate cache efficiency report"""
        report = {}
        
        for model_name in self.metrics['prediction_times'].keys():
            hits = self.metrics['cache_hits'][model_name]
            misses = self.metrics['cache_misses'][model_name]
            total = hits + misses
            
            if total > 0:
                hit_rate = (hits / total) * 100
                report[model_name] = {
                    'hits': hits,
                    'misses': misses,
                    'hit_rate': hit_rate,
                    'total_requests': total
                }
        
        return report
    
    def print_dashboard(self):
        """Print comprehensive dashboard"""
        print("\n" + "=" * 60)
        print("📊 MEGA PERFORMANCE DASHBOARD")
        print("=" * 60)
        
        # System Report
        system_report = self.get_system_report()
        print(f"\n🖥️  SYSTEM PERFORMANCE")
        print(f"   Uptime: {system_report['uptime']}")
        print(f"   CPU Usage: {system_report['cpu']['current']:.1f}% (avg: {system_report['cpu']['average']:.1f}%, peak: {system_report['cpu']['peak']:.1f}%)")
        print(f"   Memory Usage: {system_report['memory']['current_percent']:.1f}% ({system_report['memory']['current_gb']:.2f} GB)")
        
        # Model Performance
        model_report = self.get_model_performance_report()
        if model_report:
            print(f"\n🤖 MODEL PERFORMANCE")
            categories = {
                'health': ['brain_tumor_model', 'diabetes_model', 'heart_disease_model', 'parkinsons_model'],
                'spam': ['spam_classifier', 'spam_vectorizer'],
                'resume': ['resume_classifier', 'resume_tfidf', 'resume_encoder']
            }
            
            for category, model_names in categories.items():
                category_models = [m for m in model_names if m in model_report]
                if category_models:
                    print(f"\n   {category.upper()} MODELS:")
                    for model_name in category_models:
                        perf = model_report[model_name]
                        print(f"     {model_name}: {perf['avg_prediction_time_ms']:.2f}ms avg, {perf['avg_throughput']:.1f} pred/sec")
        
        # Cache Efficiency
        cache_report = self.get_cache_efficiency_report()
        if cache_report:
            print(f"\n💾 CACHE EFFICIENCY")
            for model_name, stats in cache_report.items():
                print(f"   {model_name}: {stats['hit_rate']:.1f}% hit rate ({stats['hits']}/{stats['total_requests']})")
        
        # Overall Summary
        total_models = len(model_report)
        if total_models > 0:
            avg_prediction_time = sum(m['avg_prediction_time_ms'] for m in model_report.values()) / total_models
            total_throughput = sum(m['avg_throughput'] for m in model_report.values())
            
            print(f"\n📈 OVERALL SUMMARY")
            print(f"   Active Models: {total_models}")
            print(f"   Average Prediction Time: {avg_prediction_time:.2f} ms")
            print(f"   Total System Throughput: {total_throughput:.1f} predictions/second")
            print(f"   Performance Status: {'✅ Excellent' if avg_prediction_time < 100 else '⚠️  Good' if avg_prediction_time < 300 else '❌ Needs Optimization'}")
        
        print("=" * 60)
    
    def stop_monitoring(self):
        """Stop performance monitoring"""
        self.monitoring = False
        print("Performance monitoring stopped.")

# Global dashboard instance
dashboard = MegaPerformanceDashboard()

# Usage example:
"""
# Start monitoring
dashboard.start_monitoring()

# In your prediction functions:
def predict_with_monitoring(model_name, model_function, *args, **kwargs):
    start_time = time.time()
    result = model_function(*args, **kwargs)
    end_time = time.time()
    
    prediction_time_ms = (end_time - start_time) * 1000
    dashboard.log_prediction(model_name, prediction_time_ms)
    
    return result

# Print dashboard periodically
import schedule
schedule.every(5).minutes.do(dashboard.print_dashboard)

# Keep running
while True:
    schedule.run_pending()
    time.sleep(1)
"""