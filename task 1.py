"""
AI-Powered Code Completion: Sorting Dictionaries
Comparison between AI-suggested and manual implementations
"""

import time
from typing import List, Dict, Any

# ============================================
# VERSION 1: AI-Suggested Implementation
# ============================================
# Simulating GitHub Copilot/Tabnine suggestion
def sort_dicts_ai(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    AI-suggested approach using sorted() with lambda.
    Most common pattern in modern Python.
    """
    return sorted(data, key=lambda x: x.get(key), reverse=reverse)


# ============================================
# VERSION 2: Manual Implementation
# ============================================
def sort_dicts_manual(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    Manual implementation with explicit error handling.
    Uses itemgetter for potentially better performance.
    """
    from operator import itemgetter
    
    # Filter out items without the key
    valid_items = [item for item in data if key in item]
    
    # Sort using itemgetter (faster than lambda)
    return sorted(valid_items, key=itemgetter(key), reverse=reverse)


# ============================================
# VERSION 3: In-Place Manual Implementation
# ============================================
def sort_dicts_inplace(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    In-place sorting (modifies original list).
    Most memory-efficient for large datasets.
    """
    data.sort(key=lambda x: x.get(key), reverse=reverse)
    return data


# ============================================
# TEST DATA & PERFORMANCE COMPARISON
# ============================================
def run_comparison():
    # Sample data
    students = [
        {"name": "Alice", "score": 85, "age": 20},
        {"name": "Bob", "score": 92, "age": 22},
        {"name": "Charlie", "score": 78, "age": 21},
        {"name": "Diana", "score": 95, "age": 19},
        {"name": "Eve", "score": 88, "age": 23}
    ]
    
    print("=" * 60)
    print("SORTING COMPARISON: AI vs MANUAL IMPLEMENTATIONS")
    print("=" * 60)
    
    # Test 1: Sort by score (descending)
    print("\n1. Sort by 'score' (descending):")
    print("-" * 60)
    
    result_ai = sort_dicts_ai(students.copy(), "score", reverse=True)
    print("AI Version:")
    for student in result_ai:
        print(f"  {student['name']}: {student['score']}")
    
    result_manual = sort_dicts_manual(students.copy(), "score", reverse=True)
    print("\nManual Version:")
    for student in result_manual:
        print(f"  {student['name']}: {student['score']}")
    
    # Test 2: Sort by name (ascending)
    print("\n2. Sort by 'name' (ascending):")
    print("-" * 60)
    
    result_ai = sort_dicts_ai(students.copy(), "name")
    print("AI Version:")
    for student in result_ai:
        print(f"  {student['name']}")
    
    # Test 3: Performance benchmark
    print("\n3. PERFORMANCE BENCHMARK (10,000 items):")
    print("-" * 60)
    
    # Generate large dataset
    large_data = [
        {"id": i, "value": i % 1000, "category": f"cat_{i % 10}"}
        for i in range(10000)
    ]
    
    # Benchmark AI version
    start = time.perf_counter()
    for _ in range(100):
        sort_dicts_ai(large_data.copy(), "value")
    time_ai = time.perf_counter() - start
    
    # Benchmark manual version
    start = time.perf_counter()
    for _ in range(100):
        sort_dicts_manual(large_data.copy(), "value")
    time_manual = time.perf_counter() - start
    
    # Benchmark in-place version
    start = time.perf_counter()
    for _ in range(100):
        sort_dicts_inplace(large_data.copy(), "value")
    time_inplace = time.perf_counter() - start
    
    print(f"AI Version (lambda):      {time_ai:.4f} seconds")
    print(f"Manual (itemgetter):      {time_manual:.4f} seconds")
    print(f"In-place (lambda):        {time_inplace:.4f} seconds")
    print(f"\nSpeedup (manual vs AI):   {time_ai/time_manual:.2f}x")
    
    # Test 4: Edge cases
    print("\n4. EDGE CASE HANDLING:")
    print("-" * 60)
    
    edge_data = [
        {"name": "Alice", "score": 85},
        {"name": "Bob"},  # Missing 'score' key
        {"name": "Charlie", "score": 78}
    ]
    
    print("Data with missing keys:")
    try:
        result_ai = sort_dicts_ai(edge_data, "score")
        print(f"AI Version: {len(result_ai)} items (includes None values)")
    except Exception as e:
        print(f"AI Version Error: {e}")
    
    try:
        result_manual = sort_dicts_manual(edge_data, "score")
        print(f"Manual Version: {len(result_manual)} items (filters missing keys)")
    except Exception as e:
        print(f"Manual Version Error: {e}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    run_comparison()