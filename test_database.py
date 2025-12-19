"""
Database Test Script
Test all database functionality
"""
import sys
import os
from pathlib import Path

# FIXED: Add only src to path, not src/database/src
project_root = Path(__file__).parent
src_path = project_root / 'src'

# Clear any wrong paths
sys.path = [str(src_path)] + [p for p in sys.path if 'src' not in p or p == str(src_path)]

print(f"✓ Project root: {project_root}")
print(f"✓ Python path: {sys.path[0]}")

try:
    # Import with absolute path from src
    from database.connection import init_database, add_sample_data, check_database, get_user_stats
    from database.models import User, HealthRecord, NutritionLog
    print("✅ Modules imported successfully!\n")
except ImportError as e:
    print(f"❌ Import error: {e}\n")
    print("Debugging info:")
    print(f"  - Current directory: {os.getcwd()}")
    print(f"  - src path exists: {src_path.exists()}")
    print(f"  - database folder exists: {(src_path / 'database').exists()}")
    if (src_path / 'database').exists():
        print(f"  - Files in database:")
        for f in (src_path / 'database').iterdir():
            print(f"    - {f.name}")
    sys.exit(1)


def test_database():
    """Run all database tests"""
    
    print("=" * 60)
    print("🗄️  HealthTrack Database Test")
    print("=" * 60)
    
    # Test 1: Initialize database
    print("\n🔧 Test 1: Initializing database...")
    try:
        success = init_database()
        if success:
            print("✅ Database initialized!")
        else:
            print("❌ Database initialization failed!")
            return
    except Exception as e:
        print(f"❌ Initialization error: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Test 2: Add sample data
    print("\n📝 Test 2: Adding sample data...")
    try:
        add_sample_data()
        print("✅ Sample data process completed!")
    except Exception as e:
        print(f"❌ Error adding data: {e}")
        import traceback
        traceback.print_exc()
    
    # Test 3: Check database content
    print("\n🔍 Test 3: Checking database content...")
    try:
        from database.connection import get_db
        db = get_db()
        
        # Count records
        users = db.query(User).all()
        print(f"   📊 Users in database: {len(users)}")
        
        if users:
            user = users[0]
            print(f"   👤 User: {user.full_name} ({user.email})")
            print(f"   📏 Height: {user.height} cm")
            print(f"   ⚖️  Weight: {user.weight} kg")
            print(f"   🎯 Target: {user.target_weight} kg")
            
            # Get health records
            health_records = db.query(HealthRecord).filter_by(user_id=user.id).all()
            print(f"   📈 Health records: {len(health_records)}")
            
            if health_records:
                record = health_records[0]
                print(f"   👣 Steps: {record.steps:,}")
                print(f"   🔥 Calories: {record.calories_burned}")
                print(f"   ❤️  Heart Rate: {record.heart_rate} bpm")
                print(f"   😴 Sleep: {record.sleep_hours} hours")
            
            # Get nutrition logs
            nutrition = db.query(NutritionLog).filter_by(user_id=user.id).all()
            print(f"   🍎 Nutrition logs: {len(nutrition)}")
            
            if nutrition:
                meal = nutrition[0]
                print(f"   🥗 Last meal: {meal.food_name}")
                print(f"   📊 Calories: {meal.calories}")
        
        db.close()
        print("✅ Data query successful!")
        
    except Exception as e:
        print(f"❌ Query error: {e}")
        import traceback
        traceback.print_exc()
    
    # Test 4: Get user statistics
    print("\n📊 Test 4: Getting user statistics...")
    try:
        stats = get_user_stats(1)
        if stats:
            print(f"   👤 Name: {stats['user'].full_name}")
            print(f"   ⚖️  Current Weight: {stats['user'].weight} kg")
            print(f"   🎯 Target Weight: {stats['user'].target_weight} kg")
            if stats['latest_health']:
                print(f"   👣 Latest Steps: {stats['latest_health'].steps:,}")
            print(f"   📅 Total Steps This Month: {stats['monthly_steps']:,}")
            print("✅ User stats retrieved!")
        else:
            print("❌ No user found!")
    except Exception as e:
        print(f"❌ Stats error: {e}")
        import traceback
        traceback.print_exc()
    
    # Test 5: Verify database file
    print("\n📁 Test 5: Verifying database file...")
    try:
        db_path = project_root / "data" / "healthtrack.db"
        if db_path.exists():
            size = db_path.stat().st_size
            print(f"   ✅ Database file exists: {db_path}")
            print(f"   📦 File size: {size:,} bytes")
        else:
            print(f"   ❌ Database file not found: {db_path}")
            print(f"   ℹ️  Will be created on first run")
    except Exception as e:
        print(f"❌ File check error: {e}")
    
    print("\n" + "=" * 60)
    print("✅ All Tests Completed!")
    print("=" * 60)
    print("\n💡 Next step: Run the main application")
    print("   python src/main.py")


if __name__ == "__main__":
    test_database()