import os
import sys
import zipfile
import subprocess

def main():
    print("🚀 WiFiShield AI - Minimal Dataset Acquisition Utility")
    print("=" * 60)
    print("[*] Resolving target data directory...")
    
    # Resolve the project's local data directory
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data', 'awid3')
    os.makedirs(data_dir, exist_ok=True)
    print(f"[*] Target output: {data_dir}")
    
    # 1. Ensure Kaggle API is installed
    try:
        import kaggle
    except ImportError:
        print("[!] Kaggle Python library is not installed. Installing now...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "kaggle"])
        import kaggle
        
    # 2. Check for Kaggle API Credentials
    home_dir = os.path.expanduser("~")
    kaggle_json = os.path.join(home_dir, ".kaggle", "kaggle.json")
    if not os.path.exists(kaggle_json):
        print("\n❌ CRITICAL ERROR: Kaggle API Credentials missing!")
        print("👉 Please follow these 2 quick steps:")
        print("   1. Go to https://www.kaggle.com/settings -> Click 'Create New Token'")
        print("   2. Place the downloaded 'kaggle.json' file into your home directory under:")
        print(f"      {os.path.join(home_dir, '.kaggle/')}")
        print("\nRun this script again after completing these steps.")
        return

    # 3. Initialize API
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
        api = KaggleApi()
        api.authenticate()
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return

    # 4. TARGET SPECIFIC EVIL TWIN CSVs (NO NEED FOR 43GB!)
    dataset = "suumia/awid3-dataset"
    
    # We only need 2 files for massive, deep training (~100MB total instead of 43GB!)
    files_to_download = [
        "CSV/12.Evil_Twin/Evil_Twin_1.csv",
        "CSV/12.Evil_Twin/Evil_Twin_2.csv"
    ]
    
    print("\n📦 Starting high-speed selective file acquisition...")
    for file_path in files_to_download:
        filename = os.path.basename(file_path)
        print(f"\n[*] Retrieving {filename} from {dataset}...")
        try:
            # Download specific file
            api.dataset_download_file(dataset, file_name=file_path, path=data_dir)
            
            # Kaggle downloads as <filename>.zip, we need to extract it
            zip_path = os.path.join(data_dir, f"{filename}.zip")
            
            # Check if downloaded file has extension or if it's inside a generic zip
            if os.path.exists(zip_path):
                print(f"    -> Extracting {filename}...")
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    zip_ref.extractall(data_dir)
                os.remove(zip_path)
                print(f"    ✅ Successfully unzipped to: {data_dir}")
            else:
                print(f"    ✅ Successfully acquired raw file.")
                
        except Exception as e:
            print(f"    ❌ Failed to download {filename}: {e}")
            print("    💡 Make sure you accepted the Dataset Rules on Kaggle first!")
            
    print("\n" + "=" * 60)
    print("🎉 Acquisition complete!")
    print(f"📁 Cleaned files are ready in your local workspace at: {data_dir}")
    print("=" * 60)

if __name__ == "__main__":
    main()
