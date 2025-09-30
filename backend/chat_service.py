import random
from typing import List
from datetime import datetime
from models import ChatMessage, MessageSender

class ChatService:
    def __init__(self):
        self.responses = [
            "Thanks for your message! Ifal is currently working on amazing projects in web development.",
            "I can help you learn more about Ifal's work in Next.js, Motion, Framer, and Webflow.",
            "Feel free to check out Ifal's portfolio and connect on LinkedIn for collaboration opportunities!",
            "Ifal specializes in creating intuitive and visually appealing web experiences. What specific area interests you?",
            "Would you like to know more about any specific technology or project Ifal has worked on?",
            "Ifal is passionate about UI/UX design and full-stack development. Happy to share more details!",
            "Thanks for reaching out! Ifal loves connecting with fellow developers and designers.",
            "Ifal's expertise includes React, Next.js, TypeScript, and modern design systems. What would you like to explore?",
            "Feel free to browse the portfolio or reach out directly for potential collaborations!",
            "Ifal is always excited to discuss web development trends and innovative design approaches."
        ]
    
    def generate_response(self, message: str, session_id: str) -> str:
        """Generate a contextual response based on the user message"""
        message_lower = message.lower()
        
        # Context-aware responses
        if any(word in message_lower for word in ['project', 'portfolio', 'work']):
            return "Ifal has worked on various exciting projects using Next.js, React, and modern design frameworks. Each project focuses on creating exceptional user experiences with clean, intuitive interfaces."
        
        elif any(word in message_lower for word in ['technology', 'tech', 'skill', 'skills']):
            return "Ifal's tech stack includes Next.js, React, TypeScript, Framer Motion, Webflow, and modern CSS frameworks. Always exploring cutting-edge technologies to deliver the best solutions!"
        
        elif any(word in message_lower for word in ['design', 'ui', 'ux']):
            return "Design is at the heart of everything Ifal creates! Specializing in UI/UX design with a focus on minimalist aesthetics, smooth animations, and user-centered design principles."
        
        elif any(word in message_lower for word in ['contact', 'hire', 'collaboration', 'work together']):
            return "Great to hear you're interested in collaboration! You can reach out to Ifal via LinkedIn or through the contact information on the portfolio. Always open to exciting new projects!"
        
        elif any(word in message_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! Welcome to Ifal's portfolio. I'm here to help you learn more about Ifal's work in web development and design. What would you like to know?"
        
        else:
            return random.choice(self.responses)
    
    async def process_message(self, message: str, session_id: str, db) -> ChatMessage:
        """Process a user message and generate bot response"""
        # Save user message
        user_message = ChatMessage(
            session_id=session_id,
            message=message,
            sender=MessageSender.USER,
            timestamp=datetime.utcnow()
        )
        
        await db.chat_messages.insert_one(user_message.dict())
        
        # Generate and save bot response
        response_text = self.generate_response(message, session_id)
        bot_message = ChatMessage(
            session_id=session_id,
            message=response_text,
            sender=MessageSender.BOT,
            timestamp=datetime.utcnow()
        )
        
        await db.chat_messages.insert_one(bot_message.dict())
        
        return bot_message
    
    async def get_chat_history(self, session_id: str, db) -> List[ChatMessage]:
        """Retrieve chat history for a session"""
        messages = await db.chat_messages.find(
            {"session_id": session_id}
        ).sort("timestamp", 1).to_list(100)
        
        return [ChatMessage(**msg) for msg in messages]