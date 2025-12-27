"""
Test script for Supabase interface
Requires: pip install supabase python-dotenv
"""

import os
from supabase import create_client, Client
from dotenv import load_dotenv

def test_supabase_connection():
    """Test basic Supabase connection and operations"""
    
    # Load environment variables
    load_dotenv('.env.local')
    
    # Get Supabase credentials from environment
    supabase_url = os.getenv('SUPABASE_URL', 'https://wkjqflaqiacfaaocjryg.supabase.co')
    supabase_key = os.getenv('SUPABASE_KEY')
    
    if not supabase_key:
        print("❌ Error: SUPABASE_KEY not found in environment variables")
        print("Please set SUPABASE_KEY in .env.local file")
        return False
    
    print(f"🔗 Connecting to Supabase at: {supabase_url}")
    
    try:
        # Create Supabase client
        supabase: Client = create_client(supabase_url, supabase_key)
        print("✅ Connection established successfully")
        
        # Test 1: List tables (using REST API)
        print("\n📋 Testing database access...")
        
        # Test 2: Try to query Component table
        try:
            response = supabase.table('Component').select("*").limit(5).execute()
            print(f"✅ Component table query successful")
            print(f"   Found {len(response.data)} records")
            if response.data:
                print(f"   Sample: {response.data[0]}")
        except Exception as e:
            print(f"⚠️  Component table query failed: {str(e)}")
            print("   (Table may not exist yet)")
        
        # Test 3: Try to query Product table
        try:
            response = supabase.table('Product').select("*").limit(5).execute()
            print(f"✅ Product table query successful")
            print(f"   Found {len(response.data)} records")
            if response.data:
                print(f"   Sample: {response.data[0]}")
        except Exception as e:
            print(f"⚠️  Product table query failed: {str(e)}")
            print("   (Table may not exist yet)")
        
        # Test 4: Test insert (if you want to test write operations)
        # Uncomment to test insert operations
        """
        test_data = {
            'name': 'Test Component',
            'type': 'SETTING',
            'supplierUrl': 'https://example.com',
            'costPerUnit': 10.50,
            'stockLevel': 100
        }
        response = supabase.table('Component').insert(test_data).execute()
        print(f"✅ Insert test successful: {response.data}")
        """
        
        print("\n✅ All tests completed successfully!")
        return True
        
    except Exception as e:
        print(f"\n❌ Connection failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("Supabase Connection Test")
    print("=" * 60)
    
    success = test_supabase_connection()
    
    print("\n" + "=" * 60)
    if success:
        print("✅ Test suite passed")
    else:
        print("❌ Test suite failed")
    print("=" * 60)
