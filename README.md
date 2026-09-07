# Rule-Based AI Chatbot 🤖

## Project 1 --- Artificial Intelligence

This project is a simple **rule-based AI chatbot** built using Python.\
It responds to predefined user inputs using programmatic decision-making
and a continuous input loop.

## Features

-   Handles greetings such as `hello` and `hi`
-   Responds to predefined questions
-   Uses a dictionary to store chatbot responses
-   Uses input sanitization with lowercase conversion and whitespace
    removal
-   Runs continuously using a `while` loop
-   Provides a fallback response for unknown inputs
-   Supports a clean exit command using `bye`

## Technologies Used

-   Python 3

## Concepts Used

-   Variables
-   User input
-   `if`, `elif`, and `else`
-   `while` loop
-   Dictionary
-   `.lower()` and `.strip()`
-   Dictionary `.get()` method
-   Basic rule-based AI and decision-making logic

## Project Structure

``` text
AI-Chatbot-Project/
│
├── chatbot.py
└── README.md
```

## How It Works

The chatbot follows this basic process:

``` text
User Input
    ↓
Input Sanitization
    ↓
Check for Exit Command
    ↓
Search for Matching Response
    ↓
Return Response / Fallback
    ↓
Repeat Until "bye"
```

### 1. Input

The user enters a message through the terminal.

### 2. Input Sanitization

The chatbot converts the input to lowercase and removes unnecessary
spaces:

``` python
user_input = user_input.lower().strip()
```

This allows inputs such as `HELLO`, `Hello`, and `hello` to be handled
consistently.

### 3. Response Lookup

The chatbot stores predefined responses in a dictionary and uses the
user's input as a key.

``` python
reply = responses.get(
    user_input,
    "Sorry, I don't understand that."
)
```

### 4. Continuous Loop

The chatbot keeps accepting messages until the user enters:

``` text
bye
```

At that point, the program uses `break` to exit the loop.

## Example

``` text
================================
       AI CHATBOT 🤖
================================
Type 'bye' to exit the chatbot.

You: hello
Bot: Hi! How can I help you?

You: how are you
Bot: I'm doing great! Thanks for asking.

You: what is your name
Bot: I am a simple rule-based AI chatbot.

You: what can you do
Bot: I can answer simple predefined questions.

You: bye
Bot: Goodbye! Have a great day!
```

## How to Run

### 1. Install Python

Make sure Python 3 is installed on your computer.

### 2. Open the project folder

Open the project folder in VS Code or another Python-supported editor.

### 3. Run the program

Open the terminal in the project folder and run:

``` bash
python chatbot.py
```

## Learning Objective

The purpose of this project is to understand the foundations of
rule-based AI through:

-   Control flow
-   Decision-making logic
-   Input processing
-   Continuous program loops
-   Predefined responses
-   Basic AI concepts

## Project

**Project 1: Rule-Based AI Chatbot**

Built as part of the Artificial Intelligence Industrial Training
Project.
