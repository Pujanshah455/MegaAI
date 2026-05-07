#!/usr/bin/env python3
"""
Performance Dashboard for MegaAI
Monitors and displays performance metrics
"""

import os
import time
import psutil
import threading
from datetime import datetime

class PerformanceMonitor:
    def __init__(self):
        self.metrics = {
            'cpu_usage': [],
            'memory_usage': [],
            'response_times': [],
            'model_load_times': []
        }
        self.monitoring = False
    
    def start_monitoring(self):
        """Start performance monitoring in background"""
        self.monitoring = True
        monitor_thread = threading.Thread(target=self._monitor_loop)
        monitor_thread.daemon = True
        monitor_thread.start()
        print("Performance monitoring started...")
    
    def _monitor_loop(self):
        """Background monitoring loop"""
        while self.monitoring:
            try:
                # CPU Usage
                cpu_percent = psutil.cpu_percent(interval=1)
                self.metrics['cpu_usage'].append({
                    'timestamp': datetime.now().isoformat(),
                    'value': cpu_percent
                })
                
                # Memory Usage
                memory = psutil.virtual_memory()
                self.metrics['memory_usage'].append({
                    'timestamp': datetime.now().isoformat(),
                    'value': memory.percent,
                    'used': memory.used,
                    'total': memory.total
                })
                
                # Keep only last 100 measurements
                if len(self.metrics['cpu_usage']) > 100:
                    self.metrics['cpu_usage'] = self.metrics['cpu_usage'][-100:]
                if len(self.metrics['memory_usage']) > 100:
                    self.metrics['memory_usage'] = self.metrics['memory_usage'][-100:]
                
                time.sleep(5)  # Check every 5 seconds
                
            except Exception as e:
                print(f"Monitoring error: {e}")
                time.sleep(10)
    
    def stop_monitoring(self):
        """Stop performance monitoring"""
        self.monitoring = False
        print("Performance monitoring stopped.")
    
    def get_performance_report(self):
        """Generate performance report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'system_metrics': {}
        }
        
        # CPU Metrics
        if self.metrics['cpu_usage']:
            cpu_values = [m['value'] for m in self.metrics['cpu_usage'][-10:]]  # Last 10 measurements
            report['system_metrics']['cpu'] = {
                'current': cpu_values[-1] if cpu_values else 0,
                'average': sum(cpu_values) / len(cpu_values) if cpu_values else 0,
                'peak': max(cpu_values) if cpu_values else 0
            }
        
        # Memory Metrics
        if self.metrics['memory_usage']:
            memory_values = [m['value'] for m in self.metrics['memory_usage'][-10:]]
            report['system_metrics']['memory'] = {
                'current': memory_values[-1] if memory_values else 0,
                'average': sum(memory_values) / len(memory_values) if memory_values else 0,
                'peak': max(memory_values) if memory_values else 0
            }
        
        return report

def benchmark_prediction_speed(model_path, num_predictions=10):
    """Benchmark model prediction speed"""
    try:
        from tensorflow.keras.models import load_model
        import numpy as np
        import time
        
        print(f"Benchmarking {model_path}...")
        
        # Load model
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
        for i in range(num_predictions):
            start_time = time.time()
            _ = model.predict(test_input, verbose=0)
            end_time = time.time()
            times.append(end_time - start_time)
        
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print(f"  Average: {avg_time*1000:.2f} ms")
        print(f"  Min: {min_time*1000:.2f} ms")
        print(f"  Max: {max_time*1000:.2f} ms")
        print(f"  Throughput: {1/avg_time:.2f} predictions/second")
        
        return {
            'average_ms': avg_time * 1000,
            'min_ms': min_time * 1000,
            'max_ms': max_time * 1000,
            'throughput': 1/avg_time
        }
        
    except Exception as e:
        print(f"Error benchmarking {model_path}: {e}")
        return None

def main():
    # Set up monitoring
    monitor = PerformanceMonitor()
    monitor.start_monitoring()
    
    # Wait a moment for monitoring to start
    time.sleep(2)
    
    # Benchmark models
    working_dir = os.path.dirname(os.path.abspath(__file__))
    models_dir = os.path.join(working_dir, 'AI Health assitant', 'saved_models')
    
    if os.path.exists(models_dir):
        model_files = [f for f in os.listdir(models_dir) if f.endswith('.h5')]
        
        print("Model Performance Benchmarks:")
        print("=" * 50)
        
        for model_file in model_files:
            model_path = os.path.join(models_dir, model_file)
            if os.path.exists(model_path):
                benchmark_result = benchmark_prediction_speed(model_path)
                if benchmark_result:
                    print(f"\n{model_file}:")
                    print(f"  Speed: {benchmark_result['average_ms']:.2f} ms per prediction")
                    print(f"  Throughput: {benchmark_result['throughput']:.2f} pred/sec")
    
    # Show system performance
    print("\nSystem Performance:")
    print("=" * 30)
    report = monitor.get_performance_report()
    if 'system_metrics' in report:
        cpu_metrics = report['system_metrics'].get('cpu', {})
        memory_metrics = report['system_metrics'].get('memory', {})
        
        if cpu_metrics:
            print(f"CPU Usage: {cpu_metrics['current']:.1f}% (avg: {cpu_metrics['average']:.1f}%)")
        if memory_metrics:
            print(f"Memory Usage: {memory_metrics['current']:.1f}% ({memory_metrics['used']/1024/1024/1024:.1f}GB / {memory_metrics['total']/1024/1024/1024:.1f}GB)")
    
    # Stop monitoring
    monitor.stop_monitoring()
    
    print("\nPerformance optimization complete!")

if __name__ == "__main__":
    main()