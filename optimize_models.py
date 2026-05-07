#!/usr/bin/env python3
"""
Model Optimization Script for MegaAI
Optimizes TensorFlow models for better performance
"""

import os
import numpy as np
from tensorflow.keras.models import load_model
import tensorflow as tf

def optimize_model(model_path, output_path=None):
    """
    Optimize TensorFlow model for better performance
    """
    if output_path is None:
        name, ext = os.path.splitext(model_path)
        output_path = f"{name}_optimized{ext}"
    
    print(f"Optimizing model: {model_path}")
    print(f"Output path: {output_path}")
    
    try:
        # Load the model
        model = load_model(model_path, compile=False)
        print(f"Model loaded successfully. Input shape: {model.input_shape}")
        
        # Convert to TensorFlow Lite for better performance
        converter = tf.lite.TFLiteConverter.from_keras_model(model)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        
        # Convert the model
        tflite_model = converter.convert()
        
        # Save the optimized model
        with open(output_path.replace('.h5', '.tflite'), 'wb') as f:
            f.write(tflite_model)
        
        print(f"Model optimized and saved as TensorFlow Lite: {output_path.replace('.h5', '.tflite')}")
        
        # Also save optimized Keras model
        model.save(output_path, include_optimizer=False)
        print(f"Optimized Keras model saved: {output_path}")
        
        return output_path
        
    except Exception as e:
        print(f"Error optimizing model: {e}")
        return None

def benchmark_model(model_path):
    """
    Benchmark model performance
    """
    print(f"Benchmarking model: {model_path}")
    
    try:
        # Load model
        model = load_model(model_path, compile=False)
        
        # Create dummy input
        input_shape = model.input_shape
        if isinstance(input_shape, list):
            dummy_input = [np.random.rand(1, *shape[1:]).astype(np.float32) for shape in input_shape]
        else:
            dummy_input = np.random.rand(1, *input_shape[1:]).astype(np.float32)
        
        # Warm up
        for _ in range(5):
            _ = model.predict(dummy_input, verbose=0)
        
        # Benchmark
        import time
        times = []
        for i in range(20):
            start_time = time.time()
            _ = model.predict(dummy_input, verbose=0)
            end_time = time.time()
            times.append(end_time - start_time)
        
        avg_time = np.mean(times)
        std_time = np.std(times)
        
        print(f"Average prediction time: {avg_time*1000:.2f} ms")
        print(f"Standard deviation: {std_time*1000:.2f} ms")
        print(f"Throughput: {1/avg_time:.2f} predictions/second")
        
        return avg_time
        
    except Exception as e:
        print(f"Error benchmarking model: {e}")
        return None

def main():
    # Set working directory
    working_dir = os.path.dirname(os.path.abspath(__file__))
    models_dir = os.path.join(working_dir, 'AI Health assitant', 'saved_models')
    
    # List available models
    if not os.path.exists(models_dir):
        print(f"Models directory not found: {models_dir}")
        return
    
    model_files = [f for f in os.listdir(models_dir) if f.endswith('.h5')]
    
    if not model_files:
        print("No .h5 model files found")
        return
    
    print("Available models:")
    for i, model_file in enumerate(model_files):
        print(f"{i+1}. {model_file}")
    
    # Optimize each model
    for model_file in model_files:
        model_path = os.path.join(models_dir, model_file)
        
        print(f"\n{'='*50}")
        print(f"Processing: {model_file}")
        print(f"{'='*50}")
        
        # Benchmark original model
        print("Original model performance:")
        original_time = benchmark_model(model_path)
        
        # Optimize model
        optimized_path = optimize_model(model_path)
        
        if optimized_path:
            # Benchmark optimized model
            print("\nOptimized model performance:")
            optimized_time = benchmark_model(optimized_path)
            
            if original_time and optimized_time:
                improvement = ((original_time - optimized_time) / original_time) * 100
                print(f"\nPerformance improvement: {improvement:.2f}%")
        
        print()

if __name__ == "__main__":
    main()