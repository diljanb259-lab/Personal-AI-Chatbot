# Personal Chat Assistant (Rule-Based Chatbot)

A simple Rule-Based Personal Chat Assistant developed in Python. The chatbot greets the user based on the current system time and answers predefined questions using a dictionary of responses. It is a beginner-friendly project that demonstrates the use of basic Python programming concepts.

---

## Features

- Greets the user according to the current system time.
- Responds to predefined questions using a dictionary.
- Uses a function to process user input and generate responses.
- Continues the conversation until the user types **bye**.
- Simple, lightweight, and easy to understand.

---

## Technologies Used

- Python 3
- datetime module

---

## Project Structure

```
Personal-Chat-Assistant/
│
├── chatbot.py
└── README.md
```

---

## How to Run

1. Clone the repository.

```bash
git clone https://github.com/your-username/Personal-Chat-Assistant.git
```

2. Move to the project directory.

```bash
cd Personal-Chat-Assistant
```

3. Run the program.

```bash
python chatbot.py
```

---

## Example Output

```text
Enter your name: Dil Jan

Good Morning, Dil Jan

Welcome to rule based chatbot
How can I help you

Please ask me your question: hello

Bot response:
hi, Welcome, how can I help you

Please ask me your question: what is python

Bot response:
Python is a high-level, interpreted programming language known for its simple syntax and readability.


## How It Works

1. The program asks the user to enter their name.
2. It checks the current system time using the `datetime` module.
3. A greeting is displayed based on the current time.
4. The chatbot waits for the user's question.
5. It searches for a matching keyword in the response dictionary.
6. If a match is found, the corresponding response is returned.
7. If no match is found, the chatbot replies:
   ```
   I am not able tell that yet, I am in learning mode.
   ```
8. The chatbot continues running until the user enters **bye**.

---

## Python Concepts Used

- Variables
- User Input
- Dictionaries
- Functions
- While Loop
- If-Elif-Else Statements
- String Methods
- datetime Module

---

## Future Improvements

- Add more predefined questions and responses.
- Store chat history in a file.
- Allow the chatbot to learn new responses.
- Add a graphical user interface (GUI).
- Integrate AI APIs for more intelligent conversations.

---

## Author

**Dil Jan Baloch**

---

## License

This project is licensed under the MIT License.