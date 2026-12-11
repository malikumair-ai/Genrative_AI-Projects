import os
from generators.blog_writer import generate_blog
from generators.email_composer import generate_email
from generators.social_media import generate_social_caption
from generators.resume_optimizer import optimize_resume
from generators.image_to_text import analyze_image

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_screen()
    print("="*50)
    print("✨ SMART CONTENT GENERATION SUITE (Core AI) ✨")
    print("="*50)
    print("1. 📝 Blog Writer")
    print("2. 📧 Email Composer")
    print("3. 📱 Social Media Caption")
    print("4. 💼 Resume Optimizer")
    print("5. 🖼️ Image to Text (Vision)")
    print("0. Exit")
    print("="*50)
    
    choice = input("👉 Choose a tool (0-5): ").strip()
    
    if choice == '0':
        print("👋 Goodbye!")
        return
    
    try:
        if choice == '1':
            print("\n--- 📝 Blog Writer ---")
            topic = input("Topic: ")
            tone = input("Tone (Professional/Casual/Humorous): ")
            length = input("Length (Short/Medium/Long): ")
            keywords = input("Keywords (comma separated): ")
            result = generate_blog(topic, tone, length, keywords)
            
        elif choice == '2':
            print("\n--- 📧 Email Composer ---")
            sender = input("From (Your Name): ")
            recipient = input("To (Recipient Name): ")
            purpose = input("Purpose: ")
            tone = input("Tone (Professional/Friendly/Urgent): ")
            key_points = input("Key Points: ")
            result = generate_email(sender, recipient, purpose, tone, key_points)
            
        elif choice == '3':
            print("\n--- 📱 Social Media Caption ---")
            platform = input("Platform (Instagram/LinkedIn/Twitter/X/TikTok): ")
            description = input("Content Description: ")
            vibe = input("Vibe (Inspirational/Funny/Aesthetic): ")
            result = generate_social_caption(platform, description, vibe)
            
        elif choice == '4':
            print("\n--- 💼 Resume Optimizer ---")
            job_title = input("Job Title: ")
            industry = input("Industry: ")
            raw_bullet = input("Current Bullet Point: ")
            result = optimize_resume(job_title, industry, raw_bullet)
            
        elif choice == '5':
            print("\n--- 🖼️ Image to Text ---")
            image_path = input("Enter image file path (e.g., test.jpg): ").strip()
            if not os.path.exists(image_path):
                print("❌ File not found!")
                return
            print("Tasks: 1=Describe, 2=Extract Text, 3=Analyze, 4=Caption")
            task = input("Choose task (1-4): ").strip()
            result = analyze_image(image_path, task)
            
        else:
            print("❌ Invalid choice!")
            return

        # Print the beautiful AI output
        print("\n" + "="*50)
        print("🤖 AI GENERATED OUTPUT:")
        print("="*50)
        print(result)
        print("="*50 + "\n")
        
        input("Press Enter to return to main menu...")
        main() # Loop back

    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        input("Press Enter to return to main menu...")
        main()

if __name__ == "__main__":
    main()