"""
Test Nutrition Page Import
Debug why nutrition page won't load
"""
import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

print("=" * 60)
print("🔍 Testing Nutrition Page Import")
print("=" * 60)

# Test 1: Check file exists
print("\n1️⃣ Checking file existence...")
nutrition_file = src_path / 'ui' / 'pages' / 'nutrition_page.py'
print(f"   File path: {nutrition_file}")
print(f"   File exists: {nutrition_file.exists()}")

if not nutrition_file.exists():
    print("   ❌ ERROR: nutrition_page.py NOT FOUND!")
    print(f"   Expected location: {nutrition_file}")
    sys.exit(1)

# Test 2: Import ui.pages module
print("\n2️⃣ Testing ui.pages import...")
try:
    from ui import pages
    print("   ✅ ui.pages imported")
except ImportError as e:
    print(f"   ❌ ERROR: {e}")
    sys.exit(1)

# Test 3: Import NutritionPage
print("\n3️⃣ Testing NutritionPage import...")
try:
    from ui.pages.nutrition import NutritionPage
    print("   ✅ NutritionPage imported successfully!")
except ImportError as e:
    print(f"   ❌ Import Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
except Exception as e:
    print(f"   ❌ Other Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Create instance
print("\n4️⃣ Testing NutritionPage instantiation...")
try:
    page = NutritionPage()
    print("   ✅ NutritionPage instance created!")
    print(f"   Widget type: {type(page)}")
except Exception as e:
    print(f"   ❌ Error creating instance: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Check PyQt6-Charts
print("\n5️⃣ Checking PyQt6-Charts...")
try:
    from PyQt6.QtCharts import QChart, QChartView, QPieSeries
    print("   ✅ PyQt6-Charts is installed")
except ImportError:
    print("   ❌ PyQt6-Charts NOT installed!")
    print("   Run: pip install PyQt6-Charts")
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ All Tests Passed!")
print("=" * 60)
print("\n💡 Nutrition page should work. Try running the main app.")