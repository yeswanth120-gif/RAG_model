import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("🔍 Checking .env configuration...\n")

# Check required environment variables
required_vars = {
    "OPENROUTER_API_KEY": "Your OpenRouter API key",
    "PINECONE_API_KEY": "Your Pinecone API key",
    "PINECONE_ENV": "Your Pinecone environment (optional)"
}

all_good = True

for var, description in required_vars.items():
    value = os.getenv(var)
    if value:
        if var == "PINECONE_ENV" and not value:
            print(f"⚠️  {var}: Not set (optional)")
        else:
            print(f"✅ {var}: {value[:10]}... ({description})")
    else:
        print(f"❌ {var}: Missing ({description})")
        all_good = False

print("\n" + "="*50)

if all_good:
    print("✅ All required environment variables are set!")
    print("\n🚀 You can now run: python app.py")
else:
    print("❌ Some environment variables are missing!")
    print("\n📝 Please create/update your .env file with:")
    print("OPENROUTER_API_KEY=your_openrouter_api_key_here")
    print("PINECONE_API_KEY=your_pinecone_api_key_here")
    print("PINECONE_ENV=your_pinecone_environment_here")

print("\n💡 How to get API keys:")
print("🔗 OpenRouter: https://openrouter.ai/keys")
print("🔗 Pinecone: https://app.pinecone.io/")
