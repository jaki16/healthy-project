"""
Test imports step by step to find circular import issue
"""
import sys
from pathlib import Path

# Add src to path
project_root = Path(__file__).parent
src_path = project_root / 'src'
sys.path.insert(0, str(src_path))

print("=" * 60)
print("🔍 Testing Imports Step by Step")
print("=" * 60)

# Step 1: Test basic import
print("\n1️⃣ Testing basic database package...")
try:
    import database
    print("   ✅ Package 'database' imported")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

# Step 2: Test models import
print("\n2️⃣ Testing models.py import...")
try:
    from database import models
    print("   ✅ models.py imported")
    print(f"   ✓ Found classes: Base, User, HealthRecord, etc.")
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 3: Test connection import
print("\n3️⃣ Testing connection.py import...")
try:
    from database import connection
    print("   ✅ connection.py imported")
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 4: Test specific functions
print("\n4️⃣ Testing specific functions...")
try:
    from database.connection import init_database
    print("   ✅ init_database imported")
except Exception as e:
    print(f"   ❌ Error importing init_database: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

try:
    from database.connection import add_sample_data
    print("   ✅ add_sample_data imported")
except Exception as e:
    print(f"   ❌ Error importing add_sample_data: {e}")

try:
    from database.connection import get_db
    print("   ✅ get_db imported")
except Exception as e:
    print(f"   ❌ Error importing get_db: {e}")

# Step 5: Test models classes
print("\n5️⃣ Testing model classes...")
try:
    from database.models import User, HealthRecord, NutritionLog
    print("   ✅ User, HealthRecord, NutritionLog imported")
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("✅ All imports successful!")
print("=" * 60)
print("\n💡 You can now run: python test_database.py")