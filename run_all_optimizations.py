#!/usr/bin/env python3
"""
MegaAI Batch Performance Optimizer
Runs all performance optimizations for all 9 models in one command
"""

import os
import sys
import time
import subprocess
from datetime import datetime

def run_optimization_script(script_name, description):
    """Run an optimization script and return results"""
    print(f"\n🚀 Running: {description}")
    print("-" * 50)
    
    try:
        start_time = time.time()
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, timeout=300)
        end_time = time.time()
        
        if result.returncode == 0:
            print(f"✅ {description} completed successfully!")
            print(f"   Time taken: {end_time - start_time:.2f} seconds")
            if result.stdout:
                print(f"   Output: {result.stdout[:200]}...")  # First 200 chars
            return True
        else:
            print(f"❌ {description} failed!")
            print(f"   Error: {result.stderr[:200] if result.stderr else 'Unknown error'}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ {description} timed out after 5 minutes")
        return False
    except Exception as e:
        print(f"💥 {description} crashed: {e}")
        return False

def main():
    print("🤖 MEGA PERFORMANCE OPTIMIZATION BATCH PROCESS")
    print("=" * 60)
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # List of optimization scripts to run
    optimization_scripts = [
        {
            'script': 'global_model_optimizer.py',
            'description': 'Global Model Optimization (all 9 models)',
            'required': True
        },
        {
            'script': 'optimize_models.py',
            'description': 'TensorFlow Model Optimization',
            'required': False
        },
        {
            'script': 'performance_dashboard.py',
            'description': 'Performance Benchmarking',
            'required': True
        }
    ]
    
    # Check which scripts exist
    available_scripts = []
    for opt in optimization_scripts:
        if os.path.exists(opt['script']):
            available_scripts.append(opt)
        elif opt['required']:
            print(f"⚠️  Required script not found: {opt['script']}")
            return False
    
    if not available_scripts:
        print("❌ No optimization scripts found!")
        return False
    
    print(f"Found {len(available_scripts)} optimization scripts to run")
    print()
    
    # Run optimizations
    successful = 0
    failed = 0
    
    for i, opt in enumerate(available_scripts, 1):
        print(f"[{i}/{len(available_scripts)}] ", end="")
        if run_optimization_script(opt['script'], opt['description']):
            successful += 1
        else:
            failed += 1
    
    # Final summary
    print("\n" + "=" * 60)
    print("🏁 BATCH OPTIMIZATION COMPLETE")
    print("=" * 60)
    print(f"End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Successful: {successful}/{len(available_scripts)}")
    print(f"Failed: {failed}/{len(available_scripts)}")
    
    if successful == len(available_scripts):
        print("\n🎉 ALL OPTIMIZATIONS COMPLETED SUCCESSFULLY!")
        print("Your MegaAI system is now optimized for maximum performance!")
    elif successful > 0:
        print(f"\n✅ {successful} optimizations completed successfully")
        print(f"⚠️  {failed} optimizations failed - check error messages above")
    else:
        print("\n❌ All optimizations failed!")
        return False
    
    # Show next steps
    print("\n📋 NEXT STEPS:")
    print("1. Test your AI tools to verify performance improvements")
    print("2. Monitor system resources using the performance dashboard")
    print("3. Check the .model_cache directory for cached models")
    print("4. Review optimization reports in the console output")
    
    return successful > 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)