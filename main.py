import adk

def main():
    print("Welcome to your BWAI-2026 project with Google ADK!")
    # Example initialization (requires environment configuration)
    try:
        # Check if we can access the SDK components
        print(f"Using Google ADK version: {adk.__version__}")
    except Exception as e:
        print(f"ADK check failed: {e}")
        print("Tip: Ensure you have configured your environment credentials.")

if __name__ == "__main__":
    main()
