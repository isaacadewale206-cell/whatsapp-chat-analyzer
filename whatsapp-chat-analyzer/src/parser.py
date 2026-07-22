"""
WhatsApp Chat Parser Module.
Responsible for reading and parsing WhatsApp exported .txt files into structured data.
"""

import re
from datetime import datetime
from typing import List, Dict, Any, Optional

import pandas as pd

from src.config import DATE_FORMATS, SYSTEM_MESSAGES


class WhatsAppParser:
    """Main class for parsing WhatsApp chat exports."""
    
    def __init__(self):
        self.message_pattern = re.compile(
            r'(\d{1,2}/\d{1,2}/\d{2,4}),\s*(\d{1,2}:\d{2}(?:\s*[AP]M)?)\s*-\s*(.+?):\s*(.*)',
            re.IGNORECASE
        )
    
    def is_system_message(self, message: str) -> bool:
        """Check if a message is a system notification."""
        if not message:
            return True
        return any(sys_msg.lower() in message.lower() for sys_msg in SYSTEM_MESSAGES)
    
    def parse_datetime(self, date_str: str, time_str: str) -> Optional[datetime]:
        """Try multiple date formats to parse datetime."""
        for fmt in DATE_FORMATS:
            try:
                return datetime.strptime(f"{date_str}, {time_str}", fmt)
            except ValueError:
                continue
        return None
    
    def parse_file(self, file_path: str) -> List[Dict[str, Any]]:
        """Parse WhatsApp chat file and return list of messages."""
        messages = []
        current_message = None
        
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    
                    match = self.message_pattern.match(line)
                    
                    if match:
                        if current_message:
                            messages.append(current_message)
                        
                        date_str, time_str, sender, content = match.groups()
                        
                        if self.is_system_message(content):
                            continue
                        
                        dt = self.parse_datetime(date_str, time_str)
                        
                        current_message = {
                            'datetime': dt,
                            'date': date_str,
                            'time': time_str,
                            'sender': sender.strip(),
                            'message': content.strip(),
                            'message_length': len(content.strip())
                        }
                    else:
                        # Multi-line message continuation
                        if current_message:
                            current_message['message'] += f" {line}"
                            current_message['message_length'] = len(current_message['message'])
            
            if current_message:
                messages.append(current_message)
                
            print(f"✅ Successfully parsed {len(messages)} messages from {file_path}")
            return messages
            
        except Exception as e:
            print(f"❌ Error parsing file: {e}")
            return []
    
    def to_dataframe(self, messages: List[Dict[str, Any]]) -> pd.DataFrame:
        """Convert parsed messages to Pandas DataFrame."""
        if not messages:
            return pd.DataFrame()
        
        df = pd.DataFrame(messages)
        
        # Clean up
        df = df.dropna(subset=['datetime'])
        df = df[df['message'].str.strip() != '']
        
        # Add useful columns
        df['hour'] = df['datetime'].dt.hour
        df['day_name'] = df['datetime'].dt.day_name()
        df['date_only'] = df['datetime'].dt.date
        
        print(f"✅ Created DataFrame with {len(df)} valid messages")
        return df