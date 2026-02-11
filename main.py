"""Main entry point for the advanced voice-controlled PC assistant."""
import os
import sys
import logging
from datetime import datetime

from modules import (
    VoiceCapture,
    SpeechToText,
    IntentClassifier,
    LocalIntentClassifier,
    IntentValidator,
    CommandExecutor
)
from config.settings import (
    GROQ_API_KEY,
    AUDIO_FILE_PATH,
    LOG_LEVEL,
    LOG_FILE,
    ENABLE_BROWSER_AUTOMATION,
    ENABLE_DESKTOP_AUTOMATION
)


def setup_logging():
    """Configure logging."""
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(LOG_FILE),
            logging.StreamHandler()
        ]
    )


def check_api_key():
    """Check if Groq API key is configured."""
    if not GROQ_API_KEY:
        print("⚠️  WARNING: GROQ_API_KEY not set in .env file")
        print("   Using local rule-based classifier instead")
        print("   For better accuracy, get free API key: https://console.groq.com/keys")
        return False
    return True


def cleanup():
    """Remove temporary audio file."""
    if os.path.exists(AUDIO_FILE_PATH):
        try:
            os.remove(AUDIO_FILE_PATH)
        except:
            pass


def print_banner(use_ai: bool):
    """Print startup banner."""
    print("\n" + "=" * 70)
    print("🎙️  ADVANCED WINDOWS VOICE ASSISTANT")
    print("=" * 70)
    
    if use_ai:
        print("AI Mode: ✓ Groq API (Fast & Intelligent)")
    else:
        print("AI Mode: ✗ Local rule-based (Limited)")
    
    print(f"Browser Automation: {'✓ Enabled' if ENABLE_BROWSER_AUTOMATION else '✗ Disabled'}")
    print(f"Desktop Automation: {'✓ Enabled' if ENABLE_DESKTOP_AUTOMATION else '✗ Disabled'}")
    
    print("=" * 70)
    print("\n📋 SUPPORTED COMMANDS:")
    print("\n1. Simple App Launch:")
    print("   • 'open chrome' - Opens Google Chrome")
    print("   • 'open notepad' - Opens Notepad")
    print("   • 'open calculator' - Opens Calculator")
    
    print("\n2. Website Access:")
    print("   • 'open youtube' - Opens YouTube")
    print("   • 'go to gmail' - Opens Gmail")
    
    print("\n3. Advanced YouTube Controls:")
    print("   • 'play lofi on youtube' - Plays lofi music")
    print("   • 'play python tutorial on youtube' - Searches and plays video")
    print("   • 'search cats on youtube' - Searches without autoplay")
    
    print("\n4. Search Capabilities:")
    print("   • 'google how to bake a cake' - Google search")
    print("   • 'search python on github' - GitHub search")
    print("   • 'find tutorials on stackoverflow' - StackOverflow search")
    
    print("\n5. Email (Gmail):")
    print("   • 'compose email' - Opens Gmail compose")
    print("   • 'send email to john' - Opens compose with recipient")
    
    print("\n6. System Control:")
    print("   • 'increase volume' - Volume up")
    print("   • 'decrease volume' - Volume down")
    print("   • 'mute volume' - Mute/unmute")
    
    print("\n7. Exit:")
    print("   • 'exit' / 'quit' / 'goodbye'")
    
    print("\n" + "=" * 70)


def main():
    """Main execution loop."""
    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("=" * 50)
    logger.info("Voice Assistant Starting")
    logger.info("=" * 50)
    
    use_ai = check_api_key()
    print_banner(use_ai)
    
    # Initialize components
    try:
        voice_capture = VoiceCapture()
        speech_to_text = SpeechToText()
        
        # Use AI or local classifier based on API key
        if use_ai:
            try:
                intent_classifier = IntentClassifier()
                logger.info("AI classifier initialized")
            except Exception as e:
                print(f"⚠️  AI classifier failed: {e}")
                print("   Falling back to local classifier")
                intent_classifier = LocalIntentClassifier()
                use_ai = False
                logger.warning(f"AI classifier failed, using local: {e}")
        else:
            intent_classifier = LocalIntentClassifier()
            logger.info("Local classifier initialized")
        
        validator = IntentValidator()
        executor = CommandExecutor()
        
        logger.info("All components initialized successfully")
        
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        logger.error(f"Initialization failed: {e}")
        return
    
    running = True
    command_count = 0
    
    try:
        while running:
            print("\n" + "-" * 70)
            
            # Step 1: Capture voice
            try:
                audio_file = voice_capture.record()
            except Exception as e:
                print(f"❌ Recording failed: {e}")
                continue
            
            # Step 2: Convert to text
            user_text = speech_to_text.convert(audio_file)
            if not user_text:
                print("⏭️  No speech detected, try again...")
                continue
            
            # Step 3: Classify intent (with fallback)
            intent = None
            try:
                intent = intent_classifier.classify(user_text)
            except Exception as e:
                if use_ai:
                    print(f"⚠️  AI classifier error: {e}")
                    print("   Falling back to local classifier")
                    local_classifier = LocalIntentClassifier()
                    intent = local_classifier.classify(user_text)
                    logger.warning(f"AI classifier error, using local fallback: {e}")
                else:
                    raise
            
            if not intent:
                print("⏭️  Could not classify intent, try again...")
                continue
            
            # Step 4: Validate intent
            validated_intent = validator.validate(intent)
            if not validated_intent:
                print("⏭️  Intent rejected by validator, try again...")
                continue
            
            # Step 5: Execute command
            command_count += 1
            logger.info(f"Executing command #{command_count}: {validated_intent.intent}")
            running = executor.execute(validated_intent)
            
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user")
        logger.info("Interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        logger.error(f"Unexpected error: {e}", exc_info=True)
    finally:
        cleanup()
        executor.cleanup()
        print(f"\n📊 Session Statistics:")
        print(f"   Commands executed: {command_count}")
        print("\n✓ Assistant stopped")
        logger.info(f"Assistant stopped. Commands executed: {command_count}")


if __name__ == "__main__":
    main()
