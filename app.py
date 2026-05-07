import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)

# ====================================================
# PUBLIC ROUTES
# ====================================================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('public/about.html')

@app.route('/features')
def features():
    return render_template('public/features.html')

@app.route('/courses')
def courses():
    return render_template('public/courses.html')

@app.route('/contact')
def contact():
    return render_template('public/contact.html')

@app.route('/login')
def login():
    return render_template('public/login.html')

@app.route('/register')
def register():
    return render_template('public/register.html')


# ====================================================
# API ROUTES (MICROSERVICES)
# ====================================================

@app.route('/api/generate-quiz', methods=['POST'])
def generate_quiz():
    data = request.json
    content = data.get('content', '')
    
    if not content:
        return jsonify({'error': 'No content provided'}), 400
        
    try:
        # Prompt for Gemini to generate a quiz in JSON format
        prompt = f"""
        Based on the following reading material, generate a multiple-choice quiz with 3 questions.
        Return ONLY a valid JSON array of objects, with no markdown formatting or backticks.
        Each object should have this exact structure:
        {{
            "question": "The question text",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "The exact string of the correct option"
        }}
        
        Reading material:
        {content}
        """
        
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        
        # Clean up the response in case Gemini adds markdown block quotes
        result_text = response.text.strip()
        if result_text.startswith('```json'):
            result_text = result_text[7:]
        if result_text.endswith('```'):
            result_text = result_text[:-3]
            
        import json
        quiz_data = json.loads(result_text.strip())
        
        return jsonify({'quiz': quiz_data})
        
    except Exception as e:
        print(f"Error generating quiz: {e}")
        return jsonify({'error': str(e)}), 500


# ====================================================
# STUDENT ROUTES
# ====================================================

@app.route('/student/dashboard')
def student_dashboard():
    return render_template('student/dashboard.html')

@app.route('/student/my-courses')
def student_my_courses():
    return render_template('student/my_courses.html')

@app.route('/student/learning')
def student_learning():
    return render_template('student/learning.html')

@app.route('/student/quiz')
def student_quiz():
    return render_template('student/quiz.html')

@app.route('/student/certificate')
def student_certificate():
    return render_template('student/certificate.html')

@app.route('/student/progress')
def student_progress():
    return render_template('student/progress.html')


# ====================================================
# INSTRUCTOR ROUTES
# ====================================================

@app.route('/instructor/dashboard')
def instructor_dashboard():
    return render_template('instructor/dashboard.html')

@app.route('/instructor/create-course')
def instructor_create_course():
    return render_template('instructor/create_course.html')

@app.route('/instructor/manage-course')
def instructor_manage_course():
    return render_template('instructor/manage_course.html')

@app.route('/instructor/manage-quiz')
def instructor_manage_quiz():
    return render_template('instructor/manage_quiz.html')

@app.route('/instructor/analytics')
def instructor_analytics():
    return render_template('instructor/analytics.html')


# ====================================================
# ADMIN ROUTES
# ====================================================

@app.route('/admin/dashboard')
def admin_dashboard():
    return render_template('admin/dashboard.html')

@app.route('/admin/manage-users')
def admin_manage_users():
    return render_template('admin/manage_users.html')

@app.route('/admin/manage-courses')
def admin_manage_courses():
    return render_template('admin/manage_courses.html')

@app.route('/admin/manage-certificates')
def admin_manage_certificates():
    return render_template('admin/manage_certificates.html')

@app.route('/admin/analytics')
def admin_analytics():
    return render_template('admin/analytics.html')


if __name__ == '__main__':
    app.run(debug=True, port=5000)
