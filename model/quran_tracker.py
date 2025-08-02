import time
import asyncio
from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class RecitationState:
    current_index: int = 0
    mistake_buffer: List[str] = None
    last_correct_time: float = 0
    correction_in_progress: bool = False

class QuranAyahTracker:
    def __init__(self, expected_text: str):
        self.expected_words = expected_text.split()
        self.state = RecitationState()
        self.state.mistake_buffer = []
        self.MIN_CORRECTION_DELAY = 1.5  # Seconds
        self.WORD_LOOKAHEAD = 3  # Words to check ahead

    def normalize_arabic(self, word: str) -> str:
        """Normalize Arabic text for comparison"""
        return word.replace('ّ', '').replace('ْ', '').strip()

    def compare_words(self, spoken: str, expected: str) -> bool:
        return self.normalize_arabic(spoken) == self.normalize_arabic(expected)

    async def process(self, spoken_text: str) -> Optional[Dict]:
        current_time = time.time()
        
        # Cooldown period check
        if current_time - self.state.last_correct_time < self.MIN_CORRECTION_DELAY:
            return None

        words = spoken_text.split()
        if not words:
            return None

        # Check current and next words with lookahead
        for i in range(min(self.WORD_LOOKAHEAD, len(words))):
            current_word = words[-1 - i]
            
            if self.state.current_index + i >= len(self.expected_words):
                break
                
            expected_word = self.expected_words[self.state.current_index + i]
            
            if not self.compare_words(current_word, expected_word):
                self.state.mistake_buffer.append({
                    'expected': expected_word,
                    'position': self.state.current_index + i,
                    'timestamp': current_time
                })
                self.state.correction_in_progress = True
                
                return {
                    'type': 'mistake',
                    'expected': expected_word,
                    'position': self.state.current_index + i,
                    'timestamp': current_time,
                    'remaining': len(self.expected_words) - self.state.current_index
                }

        # Only confirm progress if we have consecutive matches
        if len(words) >= 2:
            consecutive_matches = 0
            for i in range(len(words)):
                if (self.state.current_index + i < len(self.expected_words) and 
                    self.compare_words(words[i], self.expected_words[self.state.current_index + i])):
                    consecutive_matches += 1
                else:
                    break
            
            if consecutive_matches >= 2:
                self.state.current_index += consecutive_matches
                self.state.last_correct_time = current_time
                self.state.correction_in_progress = False
                
                return {
                    'type': 'progress',
                    'current_index': self.state.current_index,
                    'total_words': len(self.expected_words),
                    'timestamp': current_time
                }

        return None