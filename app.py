import gradio as gr

def chatbot_reply(message, history):
    message = message.lower()
    
    if "hello" in message or "hi" in message:
        return "Hello! Main tumhara AI dost hu 😊 Kaise help karu?"
    elif "kaise ho" in message or "how are you" in message:
        return "Main badhiya! Tum sunao, padhai kaisi chal rahi?"
    elif "project" in message:
        return "Tumhara project chal gaya na? Ab tension mat lo bhai 💪"
    elif "python" in message:
        return "Python mast language hai! ML bhi isi se hota hai."
    elif "bye" in message:
        return "Bye bhai! All the best for submission 🙏"
    else:
        return "Samajh gaya... Thoda aur detail me batao kya puchna hai?"

demo = gr.ChatInterface(
    fn=chatbot_reply,
    title="Mera Simple Chatbot 🤖",
    description="Kuch bhi pucho - Hi, Kaise ho, Python, Project..."
)

demo.launch(share=True)