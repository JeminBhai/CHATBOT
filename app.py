from flask import Flask, render_template_string, request, jsonify
import re
from datetime import datetime

app = Flask(__name__)

class GMIUChatbot:
    def __init__(self):
        self.college_info = {
            'name': 'Gyanmanjari Innovative University (GMIU)',
            'location': 'Bhavnagar, Gujarat',
            'type': 'Private University',
            'website': 'gmiu.edu.in',
            'established': '2023',
            'recognitions': ['UGC', 'AICTE', 'PCI (Pharmacy)'],
            'faculty_count': '125+',
            'labs': '50+',
            'students': '2000+',
        }
        
        self.courses = {
            'engineering': {
                'programs': ['B.Tech', 'Diploma'],
                'branches': ['Computer Science & Engineering (CSE)', 'Information Technology (IT)', 
                           'Civil Engineering', 'Mechanical Engineering', 'Electronics & Communication (ECE)',
                           'AI & Data Science', 'Cyber Security'],
                'levels': ['UG', 'Diploma', 'Premium Programs']
            },
            'pharmacy': {
                'programs': ['B.Pharm', 'M.Pharm', 'Postgraduate specialisations'],
                'recognition': 'PCI recognized'
            },
            'science': {
                'programs': ['B.Sc', 'M.Sc'],
                'specializations': ['Chemistry', 'Microbiology', 'Forensic Science', 'Physics', 'Mathematics']
            },
            'commerce': {
                'programs': ['B.Com', 'M.Com'],
                'specializations': ['Honours', 'Banking & Insurance', 'Marketing', 'Finance']
            },
            'arts': {
                'programs': ['BA', 'MA'],
                'features': ['Various specializations', 'Minor/Honours courses', 'NEP-2020 framework']
            },
            'vocational': {
                'courses': ['Android & Framework', 'Animations', 'CAD/CAM', 'Certificate Programs']
            }
        }
        
        self.fees = {
            'diploma_premium': '₹89,000/year (approx)',
            'ug_premium': 'Higher fees for premium programs',
            'note': 'Premium programs have significantly higher fees. Cost vs benefit should be evaluated.'
        }
        
        self.placements = {
            'companies': ['TCS', 'Capgemini', 'and other leading companies'],
            'support': 'Decent placement support available'
        }
        
        self.pros = [
            'Broad variety of courses including newer/trendy ones (AI & Data Science, Cyber Security)',
            'Vocational & certificate options for skill-based training',
            'Premium programs with extra resources and focused paths',
            'Focus on NEP-2020 framework (minor/honours/specialization)',
            '50+ laboratories for practical learning',
            '125+ qualified faculty members'
        ]
        
        self.cons = [
            'Premium fees are significantly higher',
            'Relatively new (established 2023), alumni network still developing',
            'For technical courses, verify accreditation and resource availability on ground'
        ]
        
    def get_response(self, user_input):
        user_input_lower = user_input.lower().strip()
        
        # Enhanced greeting detection with better regex patterns
        greeting_patterns = [
            r'\b(hello|hi|hey|hii|hiii|helo|helo+)\b',
            r'\b(good\s*(morning|afternoon|evening|night))\b',
            r'\b(namaste|namaskar|greetings)\b',
            r'^(yo|sup|wassup|whatsup)\b'
        ]
        
        for pattern in greeting_patterns:
            if re.search(pattern, user_input_lower):
                return f"Hello! 👋 Welcome to {self.college_info['name']} Information Bot. I can help you with:\n\n• College details\n• Courses offered\n• Fees structure\n• Placements\n• Infrastructure\n• Admissions\n\nHow can I assist you today?"
        
        if any(word in user_input_lower for word in ['name', 'what is', 'college name', 'university name', 'gmiu']):
            return f"🎓 {self.college_info['name']} (GMIU)\n\n📍 Location: {self.college_info['location']}\n🏛️ Type: {self.college_info['type']}\n🌐 Website: {self.college_info['website']}\n📅 Established: {self.college_info['established']}"
        
        if any(word in user_input_lower for word in ['location', 'where', 'address', 'place']):
            return f"📍 GMIU is located in {self.college_info['location']}\n\n🌐 Website: {self.college_info['website']}"
        
        if any(word in user_input_lower for word in ['recognition', 'accreditation', 'approved', 'ugc', 'aicte']):
            recognitions = ', '.join(self.college_info['recognitions'])
            return f"✅ GMIU is recognized by:\n{recognitions}\n\nThe university is officially approved and recognized by major educational bodies."
        
        if any(word in user_input_lower for word in ['engineering', 'btech', 'b.tech', 'cse', 'ece', 'mechanical', 'civil']):
            branches = '\n• '.join(self.courses['engineering']['branches'])
            return f"🔧 Engineering Courses at GMIU:\n\n📚 Programs: {', '.join(self.courses['engineering']['programs'])}\n\n🎯 Branches offered:\n• {branches}\n\n📊 Levels: {', '.join(self.courses['engineering']['levels'])}"
        
        if any(word in user_input_lower for word in ['pharmacy', 'pharm', 'b.pharm', 'm.pharm']):
            return f"💊 Pharmacy Courses at GMIU:\n\n📚 Programs: {', '.join(self.courses['pharmacy']['programs'])}\n✅ Recognition: {self.courses['pharmacy']['recognition']}\n\nGMIU offers both undergraduate and postgraduate pharmacy programs with PCI recognition."
        
        if any(word in user_input_lower for word in ['science', 'bsc', 'b.sc', 'chemistry', 'physics', 'forensic']):
            specs = ', '.join(self.courses['science']['specializations'])
            return f"🔬 Science Courses at GMIU:\n\n📚 Programs: {', '.join(self.courses['science']['programs'])}\n\n🎯 Specializations available:\n{specs}"
        
        if any(word in user_input_lower for word in ['commerce', 'bcom', 'b.com', 'mcom', 'banking', 'finance']):
            specs = ', '.join(self.courses['commerce']['specializations'])
            return f"💼 Commerce Courses at GMIU:\n\n📚 Programs: {', '.join(self.courses['commerce']['programs'])}\n\n🎯 Specializations:\n{specs}"
        
        if any(word in user_input_lower for word in ['arts', 'ba', 'b.a', 'ma', 'humanities']):
            features = '\n• '.join(self.courses['arts']['features'])
            return f"🎨 Arts Courses at GMIU:\n\n📚 Programs: {', '.join(self.courses['arts']['programs'])}\n\n✨ Features:\n• {features}"
        
        if any(word in user_input_lower for word in ['vocational', 'certificate', 'android', 'animation', 'cad']):
            courses = ', '.join(self.courses['vocational']['courses'])
            return f"🛠️ Vocational & Certificate Courses:\n\n{courses}\n\nThese courses provide skill-based training for career readiness."
        
        if any(word in user_input_lower for word in ['courses', 'programs', 'what courses', 'available courses']):
            return f"📚 GMIU offers programs in:\n\n1️⃣ Engineering (B.Tech, Diploma)\nCSE, IT, Civil, Mechanical, ECE, AI & Data Science, Cyber Security\n\n2️⃣ Pharmacy (B.Pharm, M.Pharm)\n\n3️⃣ Science (B.Sc, M.Sc)\nChemistry, Microbiology, Forensic Science\n\n4️⃣ Commerce (B.Com, M.Com)\nBanking, Marketing, Finance\n\n5️⃣ Arts (BA, MA)\nVarious specializations\n\n6️⃣ Vocational & Certificate courses\n\nAsk about any specific course for more details!"
        
        if any(word in user_input_lower for word in ['fees', 'fee', 'cost', 'tuition', 'expensive', 'price']):
            return f"💰 Fee Structure at GMIU:\n\n• Diploma (Premium): {self.fees['diploma_premium']}\n• UG Premium Programs: {self.fees['ug_premium']}\n\n⚠️ Note: {self.fees['note']}\n\nFor exact fee details, please visit the admission portal or contact the university."
        
        if any(word in user_input_lower for word in ['placement', 'placements', 'job', 'companies', 'recruiting']):
            companies = ', '.join(self.placements['companies'])
            return f"💼 Placements at GMIU:\n\n✅ {self.placements['support']}\n\n🏢 Companies visiting campus:\n{companies}\n\nThe university has a dedicated placement cell to support students."
        
        if any(word in user_input_lower for word in ['infrastructure', 'facilities', 'lab', 'laboratory', 'campus']):
            return f"🏫 Infrastructure at GMIU:\n\n🔬 Laboratories: {self.college_info['labs']} labs for various subjects\n👨‍🏫 Faculty: {self.college_info['faculty_count']} qualified faculties\n👥 Student Strength: {self.college_info['students']} students\n🏗️ Modern facilities for practical learning and research"
        
        if any(word in user_input_lower for word in ['faculty', 'teacher', 'professor', 'staff']):
            return f"👨‍🏫 Faculty at GMIU:\n\n• Total Faculty: {self.college_info['faculty_count']}\n• Qualifications: Doctoral and postgraduate degrees\n• Experienced educators across all departments"
        
        if any(word in user_input_lower for word in ['admission', 'admissions', 'apply', 'how to join', 'enroll']):
            return f"📝 Admissions at GMIU:\n\n🌐 Website: {self.college_info['website']}\n📋 Admission Portal: admission.gmiu.edu.in\n\nGMIU follows NEP-2020 framework with minor/honours/specialization options.\n\nFor detailed admission procedures, eligibility criteria, and application forms, please visit the official website or contact the admissions office."
        
        if any(word in user_input_lower for word in ['pros', 'advantages', 'benefits', 'good', 'positive']):
            pros_list = '\n✓ '.join(self.pros)
            return f"✨ Advantages of GMIU:\n\n✓ {pros_list}"
        
        if any(word in user_input_lower for word in ['cons', 'disadvantages', 'drawbacks', 'negative', 'limitations']):
            cons_list = '\n⚠️ '.join(self.cons)
            return f"⚠️ Points to Consider:\n\n⚠️ {cons_list}"
        
        if any(word in user_input_lower for word in ['premium', 'premium program']):
            return f"⭐ Premium Programs at GMIU:\n\n• Higher fees with enhanced resources\n• More focused learning paths\n• Additional facilities and support\n• Available in Engineering, Science, and other streams\n\nPremium programs offer extra benefits but come at a higher cost. Evaluate the cost vs benefit before choosing."
        
        if any(word in user_input_lower for word in ['nep', 'nep 2020', 'national education']):
            return f"📋 NEP 2020 Framework:\n\nGMIU follows the National Education Policy 2020, offering:\n• Minor subjects alongside major\n• Honours programs\n• Multiple specialization options\n• Flexible learning pathways\n\nThis modern framework gives students more choices and flexibility in their education."
        
        if any(word in user_input_lower for word in ['contact', 'website', 'phone', 'email', 'reach']):
            return f"📞 Contact GMIU:\n\n🌐 Website: {self.college_info['website']}\n📋 Admission Portal: admission.gmiu.edu.in\n\nFor specific queries, please visit the official website where you'll find detailed contact information."
        
        if any(word in user_input_lower for word in ['bye', 'goodbye', 'see you', 'exit', 'quit']):
            return f"Thank you for using GMIU Information Bot! 🙏\n\nFeel free to visit us at {self.college_info['website']}\n\nGood luck with your educational journey! 🎓✨"
        
        if any(word in user_input_lower for word in ['thank', 'thanks']):
            return "You're welcome! 😊 Happy to help with any information about GMIU. Feel free to ask more questions!"
        
        if 'help' in user_input_lower:
            return "I can help you with information about GMIU:\n\n📚 Topics I can assist with:\n• College details\n• Courses offered\n• Fees structure\n• Placements\n• Infrastructure\n• Faculty information\n• Admissions process\n• Pros and cons\n• Premium programs\n\nJust ask me anything about these topics!"
        
        return "I'm not sure I understood that. 🤔\n\nI can help you with:\n• College information\n• Courses offered\n• Fees and admissions\n• Placements\n• Infrastructure\n• Faculty details\n\nTry asking: 'Tell me about engineering courses' or 'What are the fees?' or type 'help' for more options."

chatbot = GMIUChatbot()

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes">
    <title>GMIU AI Assistant</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        html, body {
            height: 100%;
            overflow: hidden;
        }
        
        body {
            font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 0;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        .floating-shapes {
            position: fixed;
            width: 100%;
            height: 100%;
            overflow: hidden;
            z-index: 0;
            pointer-events: none;
        }
        
        .shape {
            position: absolute;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 50%;
            animation: float 20s infinite ease-in-out;
        }
        
        .shape:nth-child(1) {
            width: 300px;
            height: 300px;
            left: -150px;
            top: -150px;
            animation-delay: 0s;
        }
        
        .shape:nth-child(2) {
            width: 200px;
            height: 200px;
            right: -100px;
            bottom: -100px;
            animation-delay: 2s;
        }
        
        .shape:nth-child(3) {
            width: 250px;
            height: 250px;
            left: 50%;
            top: -125px;
            animation-delay: 4s;
        }
        
        @keyframes float {
            0%, 100% { transform: translate(0, 0) rotate(0deg); }
            25% { transform: translate(50px, 50px) rotate(90deg); }
            50% { transform: translate(0, 100px) rotate(180deg); }
            75% { transform: translate(-50px, 50px) rotate(270deg); }
        }
        
        .chat-container {
            width: 100%;
            height: 100%;
            max-width: 900px;
            max-height: 90vh;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 30px;
            box-shadow: 0 30px 90px rgba(0, 0, 0, 0.3), 0 0 0 1px rgba(255, 255, 255, 0.2);
            display: flex;
            flex-direction: column;
            overflow: hidden;
            position: relative;
            z-index: 10;
            animation: slideUp 0.6s ease-out;
            margin: 20px;
        }
        
        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(50px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .chat-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px 20px;
            text-align: center;
            position: relative;
            overflow: hidden;
            flex-shrink: 0;
        }
        
        .chat-header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
            animation: ripple 8s infinite;
        }
        
        @keyframes ripple {
            0% { transform: scale(0.8) rotate(0deg); opacity: 0; }
            50% { opacity: 1; }
            100% { transform: scale(1.5) rotate(360deg); opacity: 0; }
        }
        
        .header-content {
            position: relative;
            z-index: 1;
        }
        
        .chat-header h1 {
            font-size: 26px;
            font-weight: 700;
            margin-bottom: 8px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        .chat-header p {
            font-size: 14px;
            opacity: 0.9;
        }
        
        .quick-actions {
            display: flex;
            gap: 10px;
            padding: 15px;
            background: linear-gradient(to bottom, rgba(102, 126, 234, 0.05), transparent);
            overflow-x: auto;
            flex-wrap: nowrap;
            scrollbar-width: thin;
            flex-shrink: 0;
        }
        
        .quick-actions::-webkit-scrollbar {
            height: 4px;
        }
        
        .quick-actions::-webkit-scrollbar-track {
            background: transparent;
        }
        
        .quick-actions::-webkit-scrollbar-thumb {
            background: rgba(102, 126, 234, 0.3);
            border-radius: 10px;
        }
        
        .quick-btn {
            padding: 10px 18px;
            background: white;
            border: 2px solid #667eea;
            border-radius: 20px;
            color: #667eea;
            cursor: pointer;
            transition: all 0.3s;
            font-size: 13px;
            font-weight: 600;
            white-space: nowrap;
            box-shadow: 0 2px 10px rgba(102, 126, 234, 0.1);
            flex-shrink: 0;
        }
        
        .quick-btn:hover {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.3);
        }
        
        .quick-btn:active {
            transform: scale(0.95);
        }
        
        .chat-messages {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            overflow-x: hidden;
            background: linear-gradient(to bottom, #f8f9ff, #ffffff);
            scroll-behavior: smooth;
            -webkit-overflow-scrolling: touch;
            min-height: 0;
        }
        
        .message {
            margin-bottom: 18px;
            display: flex;
            animation: messageSlide 0.4s ease-out;
            align-items: flex-start;
        }
        
        @keyframes messageSlide {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .message.user {
            justify-content: flex-end;
        }
        
        .message-avatar {
            width: 36px;
            height: 36px;
            min-width: 36px;
            min-height: 36px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            flex-shrink: 0;
        }
        
        .message.bot .message-avatar {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin-right: 12px;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .message.user .message-avatar {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            margin-left: 12px;
            box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
        }
        
        .message-content {
            max-width: 70%;
            padding: 14px 18px;
            border-radius: 18px;
            word-wrap: break-word;
            word-break: break-word;
            line-height: 1.6;
            white-space: pre-wrap;
            position: relative;
            font-size: 14px;
        }
        
        .message.bot .message-content {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-bottom-left-radius: 5px;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
        }
        
        .message.user .message-content {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            border-bottom-right-radius: 5px;
            box-shadow: 0 4px 15px rgba(240, 147, 251, 0.2);
        }
        
        .chat-input-container {
            padding: 20px;
            background: white;
            border-top: 1px solid rgba(102, 126, 234, 0.1);
            display: flex;
            gap: 12px;
            box-shadow: 0 -5px 20px rgba(0, 0, 0, 0.05);
            flex-shrink: 0;
            align-items: center;
        }
        
        #userInput {
            flex: 1;
            padding: 14px 20px;
            border: 2px solid #e0e7ff;
            border-radius: 25px;
            font-size: 15px;
            outline: none;
            transition: all 0.3s;
            background: #f8f9ff;
            font-family: inherit;
            resize: none;
            min-height: 50px;
            max-height: 120px;
        }
        
        #userInput:focus {
            border-color: #667eea;
            background: white;
            box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
        }
        
        #sendBtn {
            padding: 14px 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            font-size: 15px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
            position: relative;
            overflow: hidden;
            flex-shrink: 0;
            height: 50px;
            white-space: nowrap;
        }
        
        #sendBtn::before {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: translate(-50%, -50%);
            transition: width 0.6s, height 0.6s;
        }
        
        #sendBtn:hover::before {
            width: 300px;
            height: 300px;
        }
        
        #sendBtn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4);
        }
        
        #sendBtn:active {
            transform: scale(0.95);
        }
        
        .typing-indicator {
            display: none;
            padding: 14px 18px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 18px;
            border-bottom-left-radius: 5px;
            max-width: 70px;
        }
        
        .typing-indicator span {
            height: 10px;
            width: 10px;
            background: white;
            border-radius: 50%;
            display: inline-block;
            margin-right: 6px;
            animation: typing 1.4s infinite ease-in-out;
        }
        
        .typing-indicator span:nth-child(2) {
            animation-delay: 0.2s;
        }
        
        .typing-indicator span:nth-child(3) {
            animation-delay: 0.4s;
            margin-right: 0;
        }
        
        @keyframes typing {
            0%, 60%, 100% {
                transform: translateY(0);
                opacity: 0.7;
            }
            30% {
                transform: translateY(-12px);
                opacity: 1;
            }
        }
        
        ::-webkit-scrollbar {
            width: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        }
        
        /* Mobile Responsive Styles */
        @media (max-width: 768px) {
            body {
                padding: 0;
            }
            
            .chat-container {
                max-width: 100%;
                max-height: 100vh;
                height: 100vh;
                border-radius: 0;
                margin: 0;
            }
            
            .chat-header {
                padding: 18px 15px;
            }
            
            .chat-header h1 {
                font-size: 20px;
                margin-bottom: 5px;
            }
            
            .chat-header p {
                font-size: 12px;
            }
            
            .quick-actions {
                padding: 12px;
                gap: 8px;
            }
            
            .quick-btn {
                padding: 8px 14px;
                font-size: 12px;
            }
            
            .chat-messages {
                padding: 15px;
            }
            
            .message {
                margin-bottom: 15px;
            }
            
            .message-avatar {
                width: 32px;
                height: 32px;
                min-width: 32px;
                min-height: 32px;
                font-size: 16px;
            }
            
            .message.bot .message-avatar {
                margin-right: 10px;
            }
            
            .message.user .message-avatar {
                margin-left: 10px;
            }
            
            .message-content {
                max-width: 75%;
                padding: 12px 16px;
                font-size: 14px;
                border-radius: 16px;
            }
            
            .chat-input-container {
                padding: 12px 15px;
                gap: 10px;
            }
            
            #userInput {
                padding: 12px 16px;
                font-size: 16px;
                min-height: 46px;
                border-radius: 23px;
            }
            
            #sendBtn {
                padding: 12px 24px;
                font-size: 14px;
                height: 46px;
            }
            
            .typing-indicator {
                padding: 12px 16px;
                max-width: 65px;
            }
            
            .typing-indicator span {
                height: 8px;
                width: 8px;
                margin-right: 5px;
            }
        }
        
        /* Small Mobile Phones */
        @media (max-width: 480px) {
            .chat-header h1 {
                font-size: 18px;
            }
            
            .chat-header p {
                font-size: 11px;
            }
            
            .quick-btn {
                padding: 7px 12px;
                font-size: 11px;
            }
            
            .message-content {
                max-width: 80%;
                font-size: 13px;
                padding: 11px 14px;
            }
            
            .message-avatar {
                width: 28px;
                height: 28px;
                min-width: 28px;
                min-height: 28px;
                font-size: 14px;
            }
            
            #userInput {
                font-size: 16px;
                padding: 11px 15px;
            }
            
            #sendBtn {
                padding: 11px 20px;
                font-size: 13px;
            }
        }
        
        /* Landscape orientation on mobile */
        @media (max-width: 768px) and (orientation: landscape) {
            .chat-container {
                max-height: 100vh;
            }
            
            .chat-header {
                padding: 12px 15px;
            }
            
            .chat-header h1 {
                font-size: 18px;
            }
            
            .quick-actions {
                padding: 8px 12px;
            }
            
            .chat-messages {
                padding: 12px 15px;
            }
            
            .chat-input-container {
                padding: 10px 15px;
            }
        }
        
        /* Tablet styles */
        @media (min-width: 769px) and (max-width: 1024px) {
            .chat-container {
                max-width: 95%;
                max-height: 85vh;
                margin: 20px;
            }
        }
        
        /* Large Desktop */
        @media (min-width: 1200px) {
            .chat-container {
                max-width: 1000px;
            }
        }
    </style>
</head>
<body>
    <div class="floating-shapes">
        <div class="shape"></div>
        <div class="shape"></div>
        <div class="shape"></div>
    </div>
    
    <div class="chat-container">
        <div class="chat-header">
            <div class="header-content">
                <h1>🎓 GMIU AI Assistant</h1>
                <p>Gyanmanjari Innovative University, Bhavnagar</p>
            </div>
        </div>
        
        <div class="quick-actions">
            <button class="quick-btn" onclick="sendQuickMessage('Tell me about GMIU')">🏛️ About</button>
            <button class="quick-btn" onclick="sendQuickMessage('What courses are available?')">📚 Courses</button>
            <button class="quick-btn" onclick="sendQuickMessage('Tell me about fees')">💰 Fees</button>
            <button class="quick-btn" onclick="sendQuickMessage('Placement information')">💼 Placements</button>
            <button class="quick-btn" onclick="sendQuickMessage('Infrastructure details')">🏫 Infrastructure</button>
            <button class="quick-btn" onclick="sendQuickMessage('How to apply for admission?')">📝 Admissions</button>
        </div>
        
        <div class="chat-messages" id="chatMessages">
            <div class="message bot">
                <div class="message-avatar">🤖</div>
                <div class="message-content">Hello! 👋 Welcome to Gyanmanjari Innovative University (GMIU) Information Bot. 

I can help you with:
• College details
• Courses offered
• Fees structure
• Placements
• Infrastructure
• Admissions

How can I assist you today?</div>
            </div>
        </div>
        
        <div class="chat-input-container">
            <input type="text" id="userInput" placeholder="Ask me anything about GMIU..." autocomplete="off">
            <button id="sendBtn">Send ✈️</button>
        </div>
    </div>
    
    <script>
        const chatMessages = document.getElementById('chatMessages');
        const userInput = document.getElementById('userInput');
        const sendBtn = document.getElementById('sendBtn');
        
        // Prevent body scroll on mobile
        document.body.style.overflow = 'hidden';
        document.body.style.position = 'fixed';
        document.body.style.width = '100%';
        
        function addMessage(message, isUser) {
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
            const avatar = isUser ? '👤' : '🤖';
            
            // Escape HTML to prevent XSS
            const escapedMessage = message.replace(/</g, '&lt;').replace(/>/g, '&gt;');
            
            messageDiv.innerHTML = `
                ${isUser ? '' : '<div class="message-avatar">' + avatar + '</div>'}
                <div class="message-content">${escapedMessage}</div>
                ${isUser ? '<div class="message-avatar">' + avatar + '</div>' : ''}
            `;
            chatMessages.appendChild(messageDiv);
            
            // Smooth scroll to bottom
            setTimeout(() => {
                chatMessages.scrollTop = chatMessages.scrollHeight;
            }, 100);
        }
        
        function showTypingIndicator() {
            const indicator = document.createElement('div');
            indicator.className = 'message bot';
            indicator.id = 'typing-indicator';
            indicator.innerHTML = `
                <div class="message-avatar">🤖</div>
                <div class="typing-indicator" style="display: block;">
                    <span></span><span></span><span></span>
                </div>
            `;
            chatMessages.appendChild(indicator);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }
        
        function removeTypingIndicator() {
            const indicator = document.getElementById('typing-indicator');
            if (indicator) {
                indicator.remove();
            }
        }
        
        async function sendMessage() {
            const message = userInput.value.trim();
            if (message === '') return;
            
            addMessage(message, true);
            userInput.value = '';
            
            // Reset input height
            userInput.style.height = 'auto';
            
            showTypingIndicator();
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ message: message })
                });
                
                const data = await response.json();
                
                setTimeout(() => {
                    removeTypingIndicator();
                    addMessage(data.response, false);
                }, 800);
                
            } catch (error) {
                removeTypingIndicator();
                addMessage('Sorry, something went wrong. Please try again. 😔', false);
            }
        }
        
        function sendQuickMessage(message) {
            userInput.value = message;
            sendMessage();
        }
        
        // Send button click
        sendBtn.addEventListener('click', sendMessage);
        
        // Enter key to send (Shift+Enter for new line)
        userInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
        
        // Auto-resize textarea
        userInput.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = Math.min(this.scrollHeight, 120) + 'px';
        });
        
        // Prevent zoom on input focus for iOS
        if (/iPad|iPhone|iPod/.test(navigator.userAgent)) {
            userInput.addEventListener('focus', function() {
                document.body.style.zoom = 1;
            });
        }
        
        // Handle viewport changes on mobile
        if (window.innerWidth <= 768) {
            // Adjust chat on keyboard open
            window.addEventListener('resize', function() {
                const vh = window.innerHeight * 0.01;
                document.documentElement.style.setProperty('--vh', `${vh}px`);
            });
            
            // Initial set
            const vh = window.innerHeight * 0.01;
            document.documentElement.style.setProperty('--vh', `${vh}px`);
        }
        
        // Auto-focus on desktop only
        if (window.innerWidth > 768) {
            userInput.focus();
        }
        
        // Smooth scroll initialization
        chatMessages.scrollTop = chatMessages.scrollHeight;
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    bot_response = chatbot.get_response(user_message)
    
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    print("=" * 70)
    print("🎓 GMIU CHATBOT SERVER STARTING...")
    print("=" * 70)
    print("📱 Open your browser and visit: http://127.0.0.1:5000")
    print("📱 Mobile users: Use your device's IP address")
    print("💻 Desktop: Perfect responsive design")
    print("✨ Press Ctrl+C to stop the server")
    print("=" * 70)
    app.run(debug=True, host='0.0.0.0', port=5000)