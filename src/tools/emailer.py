"""
Step 7: Send Video via Email using Resend API
"""
import resend
import os
from typing import Dict, Optional


class VideoEmailer:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("RESEND_API_KEY")
        resend.api_key = self.api_key
        
        self.from_email = "sahainavodit781@gmail.com"  
    
    def send_video_email(
        self,
        to_email: str,
        video_url: str,
        video_title: str,
        thumbnail_url: Optional[str] = None,
        original_idea: Optional[str] = None
    ) -> Dict:
        """
        Send video via email
        
        Args:
            to_email: Recipient email
            video_url: URL of generated video
            video_title: Video title
            thumbnail_url: Optional video thumbnail
            original_idea: Original user idea
            
        Returns:
            Send status
        """
        
        # Build HTML email
        html_content = self._build_email_html(
            video_url=video_url,
            video_title=video_title,
            thumbnail_url=thumbnail_url,
            original_idea=original_idea
        )
        
        try:
            # Send email using Resend
            response = resend.Emails.send({
                "from": self.from_email,
                "to": to_email,
                "subject": f"Your Video is Ready: {video_title}",
                "html": html_content
            })
            
            return {
                "success": True,
                "email_id": response.get("id"),
                "message": f"Email sent to {to_email}"
            }
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def _build_email_html(
        self,
        video_url: str,
        video_title: str,
        thumbnail_url: Optional[str],
        original_idea: Optional[str]
    ) -> str:
        """Build beautiful HTML email template"""
        
        thumbnail_html = ""
        if thumbnail_url:
            thumbnail_html = f'''
            <div style="margin: 20px 0;">
                <img src="{thumbnail_url}" 
                     alt="Video Thumbnail" 
                     style="max-width: 100%; border-radius: 8px;">
            </div>
            '''
        
        original_idea_html = ""
        if original_idea:
            original_idea_html = f'''
            <div style="background: #f5f5f5; padding: 15px; 
                        border-radius: 8px; margin: 20px 0;">
                <p style="margin: 0; color: #666; font-size: 14px;">
                    <strong>Your Original Idea:</strong><br>
                    {original_idea}
                </p>
            </div>
            '''
        
        html = f'''
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
        </head>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; 
                     color: #333; max-width: 600px; margin: 0 auto; 
                     padding: 20px;">
            
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        padding: 30px; text-align: center; border-radius: 10px;">
                <h1 style="color: white; margin: 0;">🎬 Your Video is Ready!</h1>
            </div>
            
            <div style="padding: 30px 0;">
                <h2 style="color: #333; margin-top: 0;">{video_title}</h2>
                
                {original_idea_html}
                
                {thumbnail_html}
                
                <div style="text-align: center; margin: 30px 0;">
                    <a href="{video_url}" 
                       style="display: inline-block; background: #667eea; 
                              color: white; padding: 15px 40px; 
                              text-decoration: none; border-radius: 5px; 
                              font-weight: bold; font-size: 16px;">
                        ▶️ Watch Your Video
                    </a>
                </div>
                
                <div style="background: #f9f9f9; padding: 20px; 
                            border-radius: 8px; margin: 20px 0;">
                    <h3 style="margin-top: 0; color: #667eea;">
                        📥 Download Options
                    </h3>
                    <p style="margin: 10px 0;">
                        <a href="{video_url}" download 
                           style="color: #667eea; text-decoration: none;">
                            Download Video →
                        </a>
                    </p>
                </div>
                
                <div style="border-top: 2px solid #eee; padding-top: 20px; 
                            margin-top: 30px; text-align: center; color: #999; 
                            font-size: 14px;">
                    <p>Made with ❤️ by AI Video Generator</p>
                    <p>Questions? Reply to this email anytime.</p>
                </div>
            </div>
            
        </body>
        </html>
        '''
        
        return html


