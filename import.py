import pandas as pd

# Creating a simple "Brain" for your chatbot using a DataFrame
data = {
    'question': ['hello', 'how are you', 'who are you', 'happy'],
    'answer': ['Hii, welcome!', 'I am fine, thank you', 'I am your AI buddy', 'Great to hear!']
}

df = pd.DataFrame(data)

# Example: How to look up an answer
user_input = "hello"
result = df[df['question'] == user_input]['answer']

if not result.empty:
    print(result.values[0])