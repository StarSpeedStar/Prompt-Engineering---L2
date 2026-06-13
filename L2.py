import config
from genai import generate_response

def temperature_prompt():
    print("PART 1: TEMPERATURE EXPLORATION")
    print("-" *40)
    base_prompt = input("\n Enter a creative prompt:")
    print("\n generating responses:\n")
    print("\n --- low temperature(0.1) - More deterministic ---")
    low_temp_response = generate_response(base_prompt, temperature=0.1)
    print(low_temp_response)
    print("\n --- medium temperature(0.5) - Balanced ---")
    med_temp_response = generate_response(base_prompt, temperature=0.5)
    print(med_temp_response)
    print("\n --- high temperature(0.9) - random---")
    high_temp_response = generate_response(base_prompt, temperature=0.9)
    print(high_temp_response)

    #print("PART 2: INSTRUCTION-BASED PROMPTS")
    #print("-" * 40)

if __name__ == "__main__":
    temperature_prompt()
