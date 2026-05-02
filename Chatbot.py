import pandas as pd

# 1. Your 'Brain'
data = {
    'question': ['hello', 'how are you', 'who are you', 'happy'],
    'answer': ['Hii, welcome!', 'I am fine, thank you', 'I am your AI buddy', 'Great to hear!']
}
df = pd.DataFrame(data)

print("--- Buddy Doodles Chatbot is Online ---")
print("(Type 'bye' to exit)")

# 2. The Loop to keep the chat going
while True:
    user_input = input("You: ").lower() # Get input and make it lowercase
    
    if user_input == 'bye':
        print("Bot: Goodbye! Have a great day.")
        break # This stops the loop
    
    # 3. Look up the answer
    match = df[df['question'] == user_input]
    
    if not match.empty:
        print("Bot:", match['answer'].values[0])
    else:
        print("Bot: I'm still learning! I don't know that yet.")