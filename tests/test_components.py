"""Test script to verify all components work correctly."""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.models import Intent
from modules.intent_classifier import IntentClassifier
from modules.local_intent_classifier import LocalIntentClassifier
from modules.validator import IntentValidator
from config.settings import GROQ_API_KEY


def test_intent_model():
    """Test Intent model validation."""
    print("Testing Intent Model...")
    
    # Valid intent
    intent = Intent(
        intent="play_video",
        target="youtube",
        action="play_lofi",
        parameters={"query": "lofi music"},
        confidence="high"
    )
    print(f"  ✓ Valid intent created: {intent.intent}")
    
    # Invalid intent (should raise error)
    try:
        bad_intent = Intent(
            intent="invalid_intent",
            target="test",
            confidence="high"
        )
        print("  ❌ Should have failed validation!")
    except:
        print("  ✓ Invalid intent rejected correctly")


def test_local_classifier():
    """Test local intent classifier."""
    print("\nTesting Local Classifier...")
    
    classifier = LocalIntentClassifier()
    
    test_cases = [
        ("open chrome", "open_app", "chrome"),
        ("play lofi on youtube", "play_video", "youtube"),
        ("google python tutorial", "search", "google"),
        ("exit", "exit", ""),
    ]
    
    for text, expected_intent, expected_target in test_cases:
        result = classifier.classify(text)
        if result.intent == expected_intent and result.target == expected_target:
            print(f"  ✓ '{text}' → {result.intent} ({result.target})")
        else:
            print(f"  ❌ '{text}' → Expected {expected_intent}/{expected_target}, got {result.intent}/{result.target}")


def test_ai_classifier():
    """Test AI intent classifier."""
    if not GROQ_API_KEY:
        print("\nSkipping AI Classifier (no API key)")
        return
    
    print("\nTesting AI Classifier...")
    
    try:
        classifier = IntentClassifier()
        
        test_cases = [
            "play lofi music on youtube",
            "search for python tutorials on github",
            "compose an email to john",
        ]
        
        for text in test_cases:
            result = classifier.classify(text)
            if result:
                print(f"  ✓ '{text}'")
                print(f"     → Intent: {result.intent}, Target: {result.target}")
                if result.action:
                    print(f"     → Action: {result.action}")
                if result.parameters:
                    print(f"     → Parameters: {result.parameters}")
            else:
                print(f"  ❌ Failed to classify: {text}")
                
    except Exception as e:
        print(f"  ❌ AI Classifier error: {e}")


def test_validator():
    """Test intent validator."""
    print("\nTesting Validator...")
    
    validator = IntentValidator()
    
    # Valid intent
    valid_intent = Intent(
        intent="open_app",
        target="chrome",
        confidence="high"
    )
    result = validator.validate(valid_intent)
    if result:
        print("  ✓ Valid intent accepted")
    else:
        print("  ❌ Valid intent rejected!")
    
    # Low confidence intent
    low_conf_intent = Intent(
        intent="open_app",
        target="chrome",
        confidence="low"
    )
    result = validator.validate(low_conf_intent)
    if not result:
        print("  ✓ Low confidence intent rejected")
    else:
        print("  ❌ Low confidence intent should be rejected!")
    
    # Missing target
    no_target_intent = Intent(
        intent="open_app",
        target="",
        confidence="high"
    )
    result = validator.validate(no_target_intent)
    if not result:
        print("  ✓ Intent without target rejected")
    else:
        print("  ❌ Intent without target should be rejected!")


def main():
    """Run all tests."""
    print("=" * 60)
    print("VOICE ASSISTANT COMPONENT TESTS")
    print("=" * 60)
    
    try:
        test_intent_model()
        test_local_classifier()
        test_ai_classifier()
        test_validator()
        
        print("\n" + "=" * 60)
        print("✓ ALL TESTS COMPLETED")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
