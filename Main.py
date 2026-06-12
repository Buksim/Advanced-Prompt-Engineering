from hf import Generate_Response
import time

def Temperatir_Prompt_Activity():
    print("=" * 70)
    print("ADVANCED PROMPT ENGINEERING: TEMPERATURE + INSTRUCTIONS")
    print("=" * 70)
    
    # PART 1: TEMPERATURE
    print("\nPART 1: TEMPERATURE EXPLORATION")
    Base = input("Enter a Creative Prompt: ").strip()
    
    for t, label in [(0.1, "LOW(0.1)- Deterministic"),
                     (0.5, "MEDIUM(0.5)- Balanced"),
                     (0.9, "HIGH(0.9)- Creative")]:
        print(f"\n--- {label} ---")
        print(Generate_Response(Base, Temperature=t, max_toxens=512))
        time.sleep(1) 
        
    # PART 2: INSTRUCTION-BASED PROMPTING
    print("\nPART 2: INSTRUCTION-BASED PROMPTS")
    Topic = input("Choose a Topic (e.g., Climate Change, Space Exploration): ").strip()
    Prompts = [
        f"Summarize Key Facts about {Topic} in 3-4 sentences.",
        f"Explain {Topic} as if I'm a 10-Year-Old Child.",
        f"Write a Pro/Con List About{Topic}.",
        f"Create a Fictional News Headline from 2050 abput {Topic}.",
    ]
    for i,prompt in enumerate(Prompts, 1):
        print(f"\n--- INSTRUCTION {i} ---\n{prompt}")
        print(Generate_Response(prompt, Temperature=0.7, max_toxens=512))
        time.sleep(1)
        
    # PART 3: Your Prompt
    print("\nPART 3: YOUR OWN INSTRUCTION PROMPT")
    Custom = input("Enter your Instruction-Based Prompt: ").strip()
    try:
        Temp = float(input("Set Temperature (0.1 to 1.0): ").strip())
        if not (0.1 <= Temp <= 1.0): raise ValueError
    except ValueError:
        print("Invalid Temperature. Using 0.7")
        Temp = 0.7
        
    print(f"\n--- YOUR PROMPT @ TEMPERATURE {Temp} ---\n")
    print(Generate_Response(Custom, Temperature=Temp, max_toxens=512))
    
    # Reflection + Challenge
    print("\nREFLECTION:")
    print("1) What Changed when Promprs became more specific?")
    print("2) What Improved When Context was Added?")
    print("3) Which Prompt Felt most Useful and Why?")
    print("\nCHALLENGE: Create a Prompt Chain:")
    print("Generate Content -> Rewrute with Constraints -> Create a Sequel (Try Different Temps).")
    
def Pseudo_Stream(Text, Delay=0.013):
    for ch in Text:
        print(ch, end="", flush=True)
        time.sleep(Delay)
    print()
    
def Bonus_Stream():
    Choice = input("\nBONUS: Streaming-Like Output? (y/n): ").lower().strip()
    if Choice == "y":
        Prompt = input("Enter a Prompt: ").strip()
        Response = Generate_Response(Prompt, Temperature=0.7, max_toxens=512)
        print("\nStreaming-like Response (Not Real Streaming):\n")
        Pseudo_Stream(Response)
        
if __name__ == "__main__":
    Temperatir_Prompt_Activity()
    Bonus_Stream()
    