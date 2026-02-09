"""
Simple test to verify that the main module can be imported without errors.
"""
def test_main_import():
    """Test that main module can be imported."""
    try:
        from src.cli.main import TodoCLI, main
        assert TodoCLI is not None
        assert main is not None
        print("Main module imported successfully!")
    except ImportError as e:
        print(f"Import error: {e}")
        raise

if __name__ == "__main__":
    test_main_import()