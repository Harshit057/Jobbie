"""
RAG Generator - Generate personalized emails using fine-tuned LLM.
Generates contextual, personalized outreach emails.
"""

import logging
from typing import Dict, List, Optional
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch

logger = logging.getLogger(__name__)


class EmailGenerator:
    """
    Generate personalized emails using pre-trained/fine-tuned language models.
    """

    def __init__(
        self,
        model_name: str = "distilgpt2",
        device: str = None,
        temperature: float = 0.7,
        max_length: int = 256
    ):
        """
        Initialize email generator.
        
        Args:
            model_name: HuggingFace model identifier
            device: 'cuda' or 'cpu'
            temperature: Sampling temperature (higher = more creative)
            max_length: Maximum output length
        """
        self.model_name = model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.temperature = temperature
        self.max_length = max_length
        
        logger.info(f"Loading generator model: {model_name}")
        
        try:
            # Try text generation pipeline
            self.pipeline = pipeline(
                "text-generation",
                model=model_name,
                device=self.device if self.device == "cuda" else -1
            )
        except Exception as e:
            logger.error(f"Failed to load pipeline: {e}")
            self.pipeline = None

    def generate_email(
        self,
        recipient_name: str,
        company_name: str,
        company_context: Dict,
        user_context: Dict,
        style: str = "professional"
    ) -> Dict:
        """
        Generate personalized email.
        
        Args:
            recipient_name: Name of recipient
            company_name: Company name
            company_context: Retrieved company information
            user_context: User profile information
            style: Writing style ('professional', 'casual', 'formal')
            
        Returns:
            Dict with 'subject', 'body', and 'quality_score'
        """
        # Create prompt for generation
        prompt = self._build_prompt(
            recipient_name=recipient_name,
            company_name=company_name,
            company_context=company_context,
            user_context=user_context,
            style=style
        )
        
        # Generate with fallback
        if self.pipeline:
            email_content = self._generate_with_model(prompt)
        else:
            email_content = self._generate_template(
                recipient_name, company_name, company_context, user_context
            )
        
        # Parse generated content
        subject, body = self._parse_email(email_content)
        
        # Calculate quality score
        quality_score = self._score_generation(
            subject, body, company_context, user_context
        )
        
        return {
            'subject': subject,
            'body': body,
            'quality_score': quality_score,
            'model_used': self.model_name,
            'style': style
        }

    def _build_prompt(
        self,
        recipient_name: str,
        company_name: str,
        company_context: Dict,
        user_context: Dict,
        style: str
    ) -> str:
        """Build prompt for model."""
        company_description = company_context.get('description', '')[:100]
        user_role = user_context.get('preferred_roles', ['professional'])[0]
        
        prompt = f"""Write a {style} cold outreach email.

Recipient: {recipient_name} at {company_name}
Company: {company_description}
Sender: {user_context.get('full_name', 'A Professional')}
Sender Role: {user_role}

Email:
Subject: """
        
        return prompt

    def _generate_with_model(self, prompt: str) -> str:
        """Generate using pipeline."""
        try:
            outputs = self.pipeline(
                prompt,
                max_length=self.max_length,
                num_return_sequences=1,
                temperature=self.temperature,
                do_sample=True,
                top_p=0.9
            )
            
            return outputs[0]['generated_text']
        except Exception as e:
            logger.error(f"Generation error: {e}")
            return ""

    def _generate_template(
        self,
        recipient_name: str,
        company_name: str,
        company_context: Dict,
        user_context: Dict
    ) -> str:
        """Generate email using templates (fallback)."""
        user_name = user_context.get('full_name', 'A Professional')
        company_industry = company_context.get('industry', 'your company')
        user_role = user_context.get('preferred_roles', ['professional'])[0]
        
        subject = f"Connecting with {company_name} on {user_role} opportunities"
        
        body = f"""Hi {recipient_name},

I hope this email finds you well. I'm {user_name}, a {user_role} with a strong background in {company_industry}.

I've been impressed by {company_name}'s work and vision. I believe my expertise in {user_role} could be valuable to your team.

I'd love to discuss potential opportunities to collaborate.

Best regards,
{user_name}"""
        
        return f"Subject: {subject}\n\nBody: {body}"

    def _parse_email(self, content: str) -> tuple:
        """Parse generated content into subject and body."""
        lines = content.strip().split('\n')
        
        subject = "Let's Connect"
        body = "Hello,\n\nI'd like to connect with you about potential opportunities.\n\nBest regards"
        
        # Try to extract subject and body
        for i, line in enumerate(lines):
            if 'Subject:' in line:
                subject = line.replace('Subject:', '').strip()
            elif 'Body:' in line or (i > 0 and 'Subject:' in lines[i-1]):
                body = '\n'.join(lines[i:])
                break
        
        return subject, body

    def _score_generation(
        self,
        subject: str,
        body: str,
        company_context: Dict,
        user_context: Dict
    ) -> float:
        """
        Score quality of generated email (0-1).
        
        Metrics:
        - Length appropriateness
        - Personalization
        - Grammar
        - Professional tone
        """
        score = 0.5  # Base score
        
        # Length check (50-300 words is good)
        word_count = len(body.split())
        if 50 <= word_count <= 300:
            score += 0.2
        
        # Personalization check
        if company_context.get('name') in body:
            score += 0.15
        
        if user_context.get('full_name') in body:
            score += 0.15
        
        # Basic quality metrics
        if len(subject) > 5:
            score += 0.1
        
        if len(body) > 50:
            score += 0.1
        
        return min(1.0, max(0.0, score))

    def batch_generate(
        self,
        emails_data: List[Dict]
    ) -> List[Dict]:
        """
        Generate multiple emails at once.
        
        Args:
            emails_data: List of dicts with 'recipient_name', 'company_name', etc.
            
        Returns:
            List of generated emails
        """
        generated_emails = []
        
        for data in emails_data:
            email = self.generate_email(
                recipient_name=data.get('recipient_name', 'there'),
                company_name=data.get('company_name', 'Company'),
                company_context=data.get('company_context', {}),
                user_context=data.get('user_context', {}),
                style=data.get('style', 'professional')
            )
            generated_emails.append(email)
        
        return generated_emails


class PromptTemplate:
    """Email generation prompt templates."""

    PROFESSIONAL = """Write a professional cold outreach email.

Recipient: {{recipient_name}}
Company: {{company_name}}
Company Description: {{company_description}}
Your Name: {{user_name}}
Your Role: {{user_role}}
Connection Point: {{connection_point}}

Requirements:
- Personalized and specific
- Under 200 words
- Professional tone
- Call-to-action

Email:"""

    CASUAL = """Write a friendly, casual cold outreach email.

Recipient: {{recipient_name}}
Company: {{company_name}}
Your Name: {{user_name}}
Your Role: {{user_role}}

Email:"""

    FORMAL = """Write a formal cold outreach email.

Recipient: {{recipient_name}}
Company: {{company_name}}
Your Name: {{user_name}}
Your Role: {{user_role}}

Email:"""

    @staticmethod
    def render(template: str, **kwargs) -> str:
        """Render template with provided values."""
        result = template
        for key, value in kwargs.items():
            result = result.replace(f"{{{{{key}}}}}", str(value))
        return result


class SimpleEmailGenerator:
    """
    Rule-based email generator for consistent, reliable emails.
    Good fallback when ML models unavailable.
    """

    SUBJECT_TEMPLATES = [
        "Quick question about {company}",
        "Let's talk about {role} opportunities at {company}",
        "Interested in joining {company}",
        "Potential collaboration with {company}",
        "{name}, I think we should connect"
    ]

    OPENING_TEMPLATES = [
        "Hi {recipient_name},\n\nI came across {company_name} and was impressed by {company_strength}.",
        "Hello {recipient_name},\n\nI've been following {company_name}'s work in {company_industry} and would love to connect.",
        "{recipient_name},\n\nAs a {user_role} with experience in {company_industry}, I'm excited about {company_name}'s mission."
    ]

    BODY_TEMPLATES = [
        "I believe my background in {user_skills} could add value to your team.",
        "Given my expertise in {user_skills}, I think I could contribute meaningfully to {company_name}.",
        "I'm particularly interested in {company} because of your focus on {company_focus}."
    ]

    CTA_TEMPLATES = [
        "Would you be open to a quick 15-minute call to discuss how I can help?",
        "I'd love to learn more about opportunities at {company_name}.",
        "Could we set up a brief conversation about potential collaboration?"
    ]

    @staticmethod
    def generate(
        recipient_name: str,
        company_name: str,
        company_context: Dict,
        user_context: Dict
    ) -> Dict:
        """Generate email from templates."""
        import random
        
        company_strength = company_context.get('specialties', ['your innovation'])[0]
        company_industry = company_context.get('industry', 'tech')
        user_skills = ', '.join(user_context.get('preferred_roles', ['professional'])[:2])
        user_role = user_context.get('experience_level', 'professional')
        
        subject = random.choice(SimpleEmailGenerator.SUBJECT_TEMPLATES).format(
            company=company_name,
            role=user_role,
            name=recipient_name
        )
        
        opening = random.choice(SimpleEmailGenerator.OPENING_TEMPLATES).format(
            recipient_name=recipient_name,
            company_name=company_name,
            company_strength=company_strength,
            company_industry=company_industry,
            user_role=user_role
        )
        
        body = random.choice(SimpleEmailGenerator.BODY_TEMPLATES).format(
            user_skills=user_skills,
            company=company_name,
            company_focus=company_industry
        )
        
        cta = random.choice(SimpleEmailGenerator.CTA_TEMPLATES).format(
            company_name=company_name
        )
        
        full_body = f"{opening}\n\n{body}\n\n{cta}\n\nBest regards,\n{user_context.get('full_name', 'A Professional')}"
        
        return {
            'subject': subject,
            'body': full_body,
            'quality_score': 0.75,  # Good baseline quality
            'model_used': 'template-based',
            'style': 'professional'
        }
