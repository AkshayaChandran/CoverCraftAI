# ========== FINAL WORKING GEMINI HANDLER ==========
import google.generativeai as genai
import os
import json
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CoverCraftAI:
    def __init__(self):
        """Initialize Gemini AI with confirmed working model"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        
        print(f"\n🔧 Initializing CoverCraft AI...")
        print(f"API Key loaded: {'YES' if self.api_key and self.api_key != 'your_actual_gemini_api_key_here' else 'NO'}")
        
        if self.api_key and self.api_key != "your_actual_gemini_api_key_here":
            try:
                genai.configure(api_key=self.api_key)
                
                # USE THE CONFIRMED WORKING MODEL
                self.model_name = 'gemini-2.0-flash'
                print(f"  Using model: {self.model_name}")
                
                self.model = genai.GenerativeModel(self.model_name)
                
                # Quick test to confirm it works
                test_response = self.model.generate_content("Test connection")
                self.ai_available = True
                print(f"✅ Gemini {self.model_name} initialized SUCCESSFULLY")
                print(f"   Test response: '{test_response.text[:50]}...'")
                
            except Exception as e:
                print(f"❌ Gemini initialization failed: {e}")
                self.ai_available = False
                self.model = None
        else:
            print("❌ No valid API key found. Using enhanced demo mode.")
            self.ai_available = False
            self.model = None
    
    def analyze_resume_job(self, resume_text, job_description):
        """Smart AI-powered resume analysis"""
        print(f"\n🔍 Starting AI analysis...")
        print(f"   Resume length: {len(resume_text)} chars")
        print(f"   Job desc length: {len(job_description)} chars")
        
        if not self.ai_available or not self.model:
            print("⚠️ Using smart offline analysis")
            return self._get_smart_offline_analysis(resume_text, job_description)
        
        try:
            # OPTIMIZED prompt for better analysis
            prompt = f"""You are an expert career coach and hiring manager. Analyze this resume against the job description.

RESUME:
{resume_text[:3500]}

JOB DESCRIPTION:
{job_description[:2500]}

Provide a detailed analysis in this EXACT JSON format:
{{
  "skills_match": [list 4-6 specific technical/professional skills from resume that match job requirements],
  "experience_highlights": [list 2-3 specific experiences/achievements relevant to the job],
  "strengths": [list 2-3 key strengths for this role],
  "recommended_tone": "professional/enthusiastic/confident/formal",
  "match_score": 0-100,
  "suggested_themes": [list 2-3 main themes to emphasize in cover letter]
}}

Be specific and actionable. Focus on quantifiable achievements if mentioned.
Match score should reflect actual alignment."""
            
            print(f"📡 Calling {self.model_name} for analysis...")
            response = self.model.generate_content(prompt)
            result = response.text.strip()
            print(f"✅ Analysis received ({len(result)} chars)")
            
            # Parse JSON from response
            try:
                # Extract JSON from any code blocks
                if "```json" in result:
                    json_str = result.split("```json")[1].split("```")[0].strip()
                elif "```" in result:
                    json_str = result.split("```")[1].strip()
                else:
                    json_str = result
                
                # Clean JSON
                json_str = json_str.replace("'", '"').replace("True", "true").replace("False", "false")
                
                analysis = json.loads(json_str)
                print(f"✅ JSON parsed successfully")
                print(f"   Found {len(analysis.get('skills_match', []))} matching skills")
                print(f"   Match score: {analysis.get('match_score', 'N/A')}")
                
                return analysis
                
            except json.JSONDecodeError as je:
                print(f"⚠️ JSON parse error, extracting insights: {je}")
                return self._extract_insights_from_text(result, resume_text, job_description)
                
        except Exception as e:
            print(f"❌ Analysis error: {e}")
            return self._get_smart_offline_analysis(resume_text, job_description)
    
    def _extract_insights_from_text(self, text, resume_text, job_description):
        """Extract insights from AI response when JSON parsing fails"""
        print("🔄 Extracting insights from AI text response...")
        
        # Look for skills in the text
        skills_found = []
        skill_keywords = ['python', 'java', 'javascript', 'react', 'node', 'sql', 'aws', 'cloud', 'docker', 'git']
        
        text_lower = text.lower()
        for keyword in skill_keywords:
            if keyword in text_lower:
                skills_found.append(keyword.title())
        
        # Look for experience mentions
        experiences = []
        exp_keywords = ['experience', 'project', 'developed', 'built', 'created', 'implemented']
        sentences = text.split('.')
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in exp_keywords):
                exp = sentence.strip()[:100]
                if exp and len(exp) > 10:
                    experiences.append(exp)
        
        # Determine tone
        tone = "professional"
        if any(word in text_lower for word in ['excited', 'enthusiastic', 'passion', 'innovative']):
            tone = "enthusiastic"
        elif any(word in text_lower for word in ['formal', 'corporate', 'enterprise', 'professional']):
            tone = "formal"
        
        return {
            "skills_match": skills_found[:5] if skills_found else ["Programming", "Problem Solving", "Communication"],
            "experience_highlights": experiences[:3] if experiences else ["Software development experience", "Project work"],
            "strengths": ["Technical aptitude", "Learning ability", "Collaboration"],
            "recommended_tone": tone,
            "match_score": 78,
            "suggested_themes": ["Technical expertise", "Problem solving", "Team contribution"]
        }
    
    def _get_smart_offline_analysis(self, resume_text, job_description):
        """Comprehensive offline analysis"""
        print("🔄 Using comprehensive offline analysis engine")
        
        # Extract skills from resume
        resume_lower = resume_text.lower()
        job_lower = job_description.lower()
        
        # Technical skills mapping
        tech_skills = {
            'python': 'Python', 'java ': 'Java', 'javascript': 'JavaScript', 'typescript': 'TypeScript',
            'react': 'React', 'angular': 'Angular', 'vue': 'Vue.js', 'node': 'Node.js',
            'express': 'Express.js', 'django': 'Django', 'flask': 'Flask', 'spring': 'Spring',
            'sql': 'SQL', 'mysql': 'MySQL', 'postgresql': 'PostgreSQL', 'mongodb': 'MongoDB',
            'aws': 'AWS', 'azure': 'Azure', 'gcp': 'Google Cloud', 'docker': 'Docker',
            'kubernetes': 'Kubernetes', 'git': 'Git', 'github': 'GitHub',
            'html': 'HTML', 'css': 'CSS', 'rest': 'REST API', 'graphql': 'GraphQL',
            'agile': 'Agile/Scrum', 'devops': 'DevOps', 'ci/cd': 'CI/CD'
        }
        
        # Find matching skills
        skills_found = []
        for keyword, skill in tech_skills.items():
            if keyword in resume_lower:
                skills_found.append(skill)
        
        # Add soft skills
        soft_skills = {
            'communication': 'Communication', 'teamwork': 'Teamwork', 'leadership': 'Leadership',
            'problem solving': 'Problem Solving', 'collaboration': 'Collaboration',
            'analytical': 'Analytical Thinking', 'adapt': 'Adaptability', 'learn': 'Quick Learning'
        }
        
        for keyword, skill in soft_skills.items():
            if keyword in resume_lower:
                skills_found.append(skill)
        
        # Remove duplicates and limit
        skills_found = list(dict.fromkeys(skills_found))
        if len(skills_found) < 3:
            skills_found.extend(["Programming", "Problem Solving", "Communication"])
        skills_found = list(dict.fromkeys(skills_found))[:7]
        
        # Determine tone from job description
        tone = "professional"
        if any(word in job_lower for word in ['startup', 'fast-paced', 'innovative', 'dynamic', 'creative']):
            tone = "enthusiastic"
        elif any(word in job_lower for word in ['corporate', 'enterprise', 'financial', 'bank', 'insurance']):
            tone = "formal"
        
        # Calculate match score
        match_score = 75
        skill_words = set(resume_lower.split())
        job_words = set(job_lower.split())
        common_words = skill_words.intersection(job_words)
        
        # Bonus for technical matches
        tech_matches = len([word for word in common_words if word in tech_skills])
        match_score = min(70 + (len(common_words) * 1) + (tech_matches * 5), 95)
        
        return {
            "skills_match": skills_found,
            "experience_highlights": ["Software Development", "Project Implementation", "Technical Problem Solving"],
            "strengths": ["Technical Proficiency", "Adaptability", "Results Orientation"],
            "recommended_tone": tone,
            "match_score": match_score,
            "suggested_themes": ["Technical Excellence", "Collaborative Innovation", "Business Impact"]
        }
    
    def generate_cover_letter(self, analysis, applicant_info, job_info):
        """Generate EXCELLENT AI-powered cover letter"""
        print(f"\n📝 Generating AI-powered cover letter...")
        print(f"   Applicant: {applicant_info.get('name', 'N/A')}")
        print(f"   Position: {job_info.get('position', 'N/A')}")
        print(f"   Company: {job_info.get('company', 'N/A')}")
        
        if not self.ai_available or not self.model:
            print("⚠️ Using premium template-based letter")
            return self._generate_premium_template_letter(analysis, applicant_info, job_info)
        
        try:
            # PREMIUM prompt for outstanding cover letters
            prompt = f"""You are an expert professional writer and career consultant. Write an outstanding, personalized cover letter that will impress hiring managers.

APPLICANT INFORMATION:
- Name: {applicant_info.get('name', 'John Doe')}
- Target Position: {job_info.get('position', 'Software Engineer')}
- Target Company: {job_info.get('company', 'Technology Innovations Inc.')}

ANALYSIS INSIGHTS:
- Key Skills: {', '.join(analysis.get('skills_match', ['technical expertise'])[:5])}
- Relevant Experience: {', '.join(analysis.get('experience_highlights', ['software development'])[:3])}
- Recommended Tone: {analysis.get('recommended_tone', 'professional').upper()}
- Match Score: {analysis.get('match_score', 75)}/100
- Key Themes: {', '.join(analysis.get('suggested_themes', ['professional growth', 'contribution']))}

WRITING REQUIREMENTS:
1. Write a 300-350 word professional cover letter
2. STRUCTURE:
   - Opening: Start with a compelling, company-specific opening line
   - Paragraph 1: Connect skills ({analysis.get('skills_match', [''])[0]}) directly to job requirements
   - Paragraph 2: Provide SPECIFIC examples/achievements from experience
   - Paragraph 3: Show genuine interest in {job_info.get('company', 'the company')} and its work
   - Closing: Strong professional closing with call to action
3. TONE: Use a {analysis.get('recommended_tone', 'professional')} yet engaging tone
4. CONTENT:
   - Include 1-2 quantifiable achievements if possible
   - Mention {job_info.get('company', 'the company')} by name at least twice
   - Show you've thought about why you want to work THERE specifically
   - Sound authentic, professional, and enthusiastic
5. FORMAT: Professional business letter format

CRITICAL: This letter should NOT sound generic. Tailor it specifically to {job_info.get('company', 'this company')}. Show that you understand what makes them unique.

COVER LETTER CONTENT:"""
            
            print(f"📡 Requesting premium AI letter from {self.model_name}...")
            response = self.model.generate_content(prompt)
            letter_content = response.text.strip()
            print(f"✅ AI letter generated successfully ({len(letter_content)} chars)")
            
            # Format professionally
            formatted_letter = self._format_as_professional_letter(letter_content, applicant_info, job_info)
            return formatted_letter
            
        except Exception as e:
            print(f"❌ AI generation error: {e}")
            print("🔄 Falling back to premium template")
            return self._generate_premium_template_letter(analysis, applicant_info, job_info)
    
    def _format_as_professional_letter(self, content, applicant_info, job_info):
        """Format AI content as professional business letter"""
        name = applicant_info.get('name', 'John Doe')
        email = applicant_info.get('email', 'email@example.com')
        
        # Clean content
        content = content.replace('```', '').strip()
        
        # Remove any existing headers if AI included them
        lines = content.split('\n')
        if 'Dear' in lines[0]:
            # AI already included salutation
            letter_body = content
        else:
            # Add salutation
            letter_body = f"Dear Hiring Manager,\n\n{content}"
        
        # Create full letter
        full_letter = f"""{name}
{email}
{datetime.now().strftime('%B %d, %Y')}

Hiring Manager
{job_info.get('company', 'Company Name')}

{letter_body}"""
        
        # Ensure proper closing
        if not any(closing in full_letter.lower() for closing in ['sincerely', 'best regards', 'regards', 'thank you']):
            full_letter += f"\n\nSincerely,\n{name}"
        
        return full_letter
    
    def _generate_premium_template_letter(self, analysis, applicant_info, job_info):
        """Generate premium quality letter using templates"""
        print("✨ Creating premium template-based cover letter")
        
        name = applicant_info.get('name', 'Akshaya')
        email = applicant_info.get('email', 'akshaya@example.com')
        company = job_info.get('company', 'Inbox')
        position = job_info.get('position', 'Software Engineer')
        skills = analysis.get('skills_match', ['Programming', 'Problem Solving', 'Communication'])
        tone = analysis.get('recommended_tone', 'professional')
        themes = analysis.get('suggested_themes', ['Technical Excellence', 'Collaboration', 'Innovation'])
        
        # Select template based on company type and tone
        company_lower = company.lower()
        
        if any(word in company_lower for word in ['tech', 'software', 'ai', 'data', 'cloud', 'startup']):
            letter_body = self._tech_innovation_template(name, company, position, skills, themes)
        elif any(word in company_lower for word in ['bank', 'finance', 'capital', 'investment', 'corporate']):
            letter_body = self._corporate_excellence_template(name, company, position, skills, themes)
        elif tone == "enthusiastic":
            letter_body = self._enthusiastic_engagement_template(name, company, position, skills, themes)
        else:
            letter_body = self._professional_excellence_template(name, company, position, skills, themes)
        
        # Format as professional letter
        return f"""{name}
{email}
{datetime.now().strftime('%B %d, %Y')}

Hiring Manager
{company}

{letter_body}

Sincerely,
{name}"""
    
    def _tech_innovation_template(self, name, company, position, skills, themes):
        """Template for tech/innovation companies"""
        return f"""Dear Hiring Manager,

I am writing with great enthusiasm to apply for the {position} position at {company}. With a robust background in {', '.join(skills[:3])} and a passion for cutting-edge technology solutions, I am excited by the opportunity to contribute to your team's innovative work.

In my recent experience, I have focused on developing scalable applications that leverage modern frameworks and architectures. For instance, I implemented a solution using {skills[0] if skills else 'advanced technologies'} that resulted in measurable improvements in system performance and user experience. My approach combines technical expertise with a focus on clean, maintainable code and collaborative problem-solving—values that I see reflected in {company}'s approach to technology development.

What particularly draws me to {company} is your reputation for pushing the boundaries of innovation in the tech industry. I have followed your achievements in [specific area if known, otherwise: creating impactful digital solutions] and am impressed by your commitment to excellence. My skills in {skills[1] if len(skills) > 1 else 'key technical areas'} align closely with your requirements, and I am eager to apply them to the challenges your team is tackling.

Beyond technical capabilities, I bring strong analytical skills, a collaborative mindset, and a dedication to continuous learning. I thrive in environments that encourage creativity and innovation, and I am confident that I can make meaningful contributions to {company}'s projects from the outset.

I am excited by the possibility of joining your team and contributing to {company}'s continued innovation and success."""
    
    def _corporate_excellence_template(self, name, company, position, skills, themes):
        """Template for corporate/enterprise environments"""
        return f"""Dear Hiring Manager,

I am writing to express my strong interest in the {position} position at {company}. With a solid foundation in {', '.join(skills[:3])} and experience delivering reliable, enterprise-grade solutions, I believe my qualifications align well with the requirements for this role.

Throughout my career, I have demonstrated the ability to develop and maintain robust applications that meet both technical specifications and business objectives. My experience with {skills[0] if skills else 'enterprise technologies'} has provided me with a comprehensive understanding of software development best practices, from requirements analysis through deployment and ongoing maintenance. I am particularly adept at working within established frameworks to deliver consistent, high-quality results that support organizational goals.

{company}'s reputation for excellence and stability is what attracts me to this opportunity. I appreciate organizations that value thoroughness, reliability, and strategic thinking—principles that guide my own approach to software development and project delivery. My background has prepared me to contribute effectively in environments that prioritize precision and long-term value creation.

I am confident that my combination of technical skills, attention to detail, and professional work ethic would make me a valuable addition to your team. I am particularly interested in contributing to {company}'s technology initiatives and believe my experience has prepared me well for the challenges and opportunities this role presents.

Thank you for considering my application. I welcome the opportunity to discuss how my background and skills can benefit {company}."""
    
    def _enthusiastic_engagement_template(self, name, company, position, skills, themes):
        """Template for enthusiastic, engaging tone"""
        return f"""Dear Hiring Manager,

I am thrilled to apply for the {position} position at {company}! With expertise in {', '.join(skills[:3])} and a genuine passion for creating impactful software solutions, I am excited by the possibility of contributing to your team's success and growth.

In my previous roles, I have embraced opportunities to work on challenging projects that push technical boundaries. For example, I recently developed a solution using {skills[0] if skills else 'innovative approaches'} that not only met project requirements but also introduced efficiencies that benefited the entire team. I believe in combining technical excellence with creative problem-solving, and I'm always eager to learn new technologies and methodologies that can improve outcomes.

What excites me most about {company} is your dynamic approach to [mention specific area if known, otherwise: technology and innovation]. I've been following your work and am truly impressed by what you're accomplishing. The opportunity to bring my skills in {skills[1] if len(skills) > 1 else 'software development'} to an organization that values innovation and impact is incredibly appealing to me.

I bring not only technical skills but also energy, creativity, and a collaborative spirit to every project. I love working with teams to tackle complex problems and find elegant solutions, and I'm confident that my enthusiastic approach would be a great fit for your culture.

I'm genuinely excited about the possibility of joining {company} and contributing to your important work. Thank you for considering my application!"""
    
    def _professional_excellence_template(self, name, company, position, skills, themes):
        """General professional excellence template"""
        return f"""Dear Hiring Manager,

I am writing to express my interest in the {position} position at {company}. With a strong background in {', '.join(skills[:3])} and a commitment to delivering high-quality software solutions, I am confident in my ability to excel in this role and contribute meaningfully to your organization.

Throughout my experience in software development, I have focused on creating solutions that are both technically robust and aligned with business objectives. My work with {skills[0] if skills else 'modern technologies'} has equipped me with the skills to address complex challenges while maintaining standards of code quality, maintainability, and scalability. I particularly value collaborative approaches that bring together diverse perspectives to achieve optimal results.

I have long admired {company}'s work in [mention specific area if known, otherwise: the technology sector] and am impressed by your commitment to excellence. The opportunity to contribute to an organization with your reputation and impact is professionally compelling. My skills in {skills[1] if len(skills) > 1 else 'key technical areas'} align well with your requirements, and I am eager to apply them to support {company}'s goals.

Beyond technical proficiency, I bring strong analytical abilities, a dedication to continuous improvement, and a collaborative approach to problem-solving. These qualities have consistently enabled me to adapt to new challenges and contribute effectively in team environments.

Thank you for considering my application. I look forward to the possibility of discussing how my experience and skills can support {company}'s objectives and contribute to your ongoing success."""
    
    def plan_agentic_workflow(self, job_info, cover_letter):
        """Plan intelligent agentic workflow"""
        # Note: applicant_info should be passed or available in session state
        applicant_name = "Applicant"  # Default, should come from your app
        
        return {
            "send_email": True,
            "email_subject": f"Application: {job_info.get('position', 'Position')} at {job_info.get('company', 'Company')} - {applicant_name}",
            "schedule_followup": True,
            "followup_days": 7,
            "followup_notes": f"Follow up regarding {job_info.get('position', 'position')} application. Reference enthusiasm and specific skills mentioned in cover letter."
        }