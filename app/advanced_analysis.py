import re
from collections import Counter
from typing import Dict, List, Tuple

class AdvancedAnalyzer:
    """Advanced NLP analysis for journal entries"""
    
    # Sentiment words
    POSITIVE_WORDS = {
        'happy', 'joyful', 'great', 'excellent', 'wonderful', 'amazing', 'fantastic',
        'good', 'love', 'beautiful', 'perfect', 'awesome', 'brilliant', 'grateful',
        'blessed', 'proud', 'confident', 'successful', 'accomplished', 'energetic'
    }
    
    NEGATIVE_WORDS = {
        'sad', 'depressed', 'anxious', 'worried', 'stressed', 'angry', 'frustrated',
        'disappointed', 'lonely', 'afraid', 'scared', 'terrible', 'awful', 'horrible',
        'hate', 'disgusted', 'desperate', 'hopeless', 'helpless', 'weak', 'exhausted'
    }
    
    MENTAL_HEALTH_KEYWORDS = {
        'sleep': 'sleep/rest patterns',
        'tired': 'fatigue levels',
        'exercise': 'physical activity',
        'eat': 'nutrition/eating habits',
        'drink': 'hydration/substance use',
        'medication': 'medication/treatment',
        'therapy': 'professional help',
        'support': 'social support',
        'relationship': 'relationships',
        'work': 'work/career stress',
        'school': 'academic stress',
        'money': 'financial concerns',
        'family': 'family issues',
        'friend': 'friendships',
        'health': 'health concerns'
    }
    
    @staticmethod
    def analyze(text: str) -> Dict:
        """Comprehensive text analysis"""
        analyzer = AdvancedAnalyzer()
        
        return {
            'sentiment': analyzer.get_sentiment(text),
            'text_metrics': analyzer.get_text_metrics(text),
            'keywords': analyzer.extract_keywords(text),
            'themes': analyzer.detect_themes(text),
            'insights': analyzer.generate_insights(text)
        }
    
    @staticmethod
    def get_sentiment(text: str) -> Dict:
        """Analyze sentiment"""
        text_lower = text.lower()
        words = set(re.findall(r'\b\w+\b', text_lower))
        
        positive_score = len(words & AdvancedAnalyzer.POSITIVE_WORDS)
        negative_score = len(words & AdvancedAnalyzer.NEGATIVE_WORDS)
        
        total = positive_score + negative_score
        
        if total == 0:
            sentiment_label = "neutral"
            sentiment_score = 0.5
        else:
            sentiment_score = positive_score / total
            if sentiment_score >= 0.7:
                sentiment_label = "very positive"
            elif sentiment_score >= 0.55:
                sentiment_label = "positive"
            elif sentiment_score >= 0.45:
                sentiment_label = "neutral"
            elif sentiment_score >= 0.3:
                sentiment_label = "negative"
            else:
                sentiment_label = "very negative"
        
        return {
            'label': sentiment_label,
            'score': round(sentiment_score, 3),
            'positive_words': positive_score,
            'negative_words': negative_score
        }
    
    @staticmethod
    def get_text_metrics(text: str) -> Dict:
        """Calculate text complexity metrics"""
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        words = text.split()
        
        total_words = len(words)
        total_sentences = len(sentences)
        
        avg_word_length = sum(len(w) for w in words) / total_words if total_words > 0 else 0
        avg_sentence_length = total_words / total_sentences if total_sentences > 0 else 0
        
        # Flesch Kincaid Grade Level approximation
        complexity = min(18, (0.39 * avg_sentence_length + 11.8 * avg_word_length - 15.59))
        
        return {
            'word_count': total_words,
            'sentence_count': total_sentences,
            'avg_word_length': round(avg_word_length, 2),
            'avg_sentence_length': round(avg_sentence_length, 2),
            'text_complexity': max(1, round(complexity, 1)),
            'language_depth': 'basic' if complexity < 6 else 'moderate' if complexity < 12 else 'advanced'
        }
    
    @staticmethod
    def extract_keywords(text: str) -> Dict:
        """Extract key topics"""
        text_lower = text.lower()
        
        # Extract potential keywords (words > 4 chars)
        words = re.findall(r'\b\w{4,}\b', text_lower)
        
        # Common words to exclude
        stop_words = {'that', 'this', 'have', 'with', 'from', 'were', 'been', 'just', 'very', 'good', 'bad', 'feel', 'like', 'really', 'think'}
        
        keywords = [w for w in words if w not in stop_words]
        word_freq = Counter(keywords).most_common(10)
        
        # Find mental health related topics
        topics = []
        for word in re.findall(r'\b\w+\b', text_lower):
            if word in AdvancedAnalyzer.MENTAL_HEALTH_KEYWORDS:
                topics.append(AdvancedAnalyzer.MENTAL_HEALTH_KEYWORDS[word])
        
        return {
            'top_keywords': [{'word': w, 'frequency': f} for w, f in word_freq],
            'health_topics': list(set(topics)),
            'keyword_count': len(keywords)
        }
    
    @staticmethod
    def detect_themes(text: str) -> Dict:
        """Detect major themes"""
        text_lower = text.lower()
        
        themes = {
            'self-reflection': len(re.findall(r'\b(myself|myself|myself|feeling|thought|realize|understand)\b', text_lower)),
            'relationships': len(re.findall(r'\b(friend|family|people|love|support|relationship|partner)\b', text_lower)),
            'goals': len(re.findall(r'\b(want|hope|goal|future|plan|dream|achieve)\b', text_lower)),
            'challenges': len(re.findall(r'\b(hard|difficult|struggle|problem|issue|challenge|worry)\b', text_lower)),
            'gratitude': len(re.findall(r'\b(grateful|thankful|appreciate|blessed|happy|love)\b', text_lower)),
        }
        
        sorted_themes = sorted(themes.items(), key=lambda x: x[1], reverse=True)
        
        return {
            'primary_themes': [t[0] for t in sorted_themes if t[1] > 0][:3],
            'theme_scores': {t[0]: t[1] for t in sorted_themes}
        }
    
    @staticmethod
    def generate_insights(text: str) -> List[str]:
        """Generate personalized insights"""
        insights = []
        text_lower = text.lower()
        
        # Insight about expressiveness
        sentiment = AdvancedAnalyzer.get_sentiment(text)
        if sentiment['positive_words'] > 5:
            insights.append("✨ You're expressing many positive emotions - this shows optimism and hope")
        if sentiment['negative_words'] > 5:
            insights.append("⚠️ Your entry contains several challenging emotions - consider reaching out for support")
        
        # Insight about reflection
        if len(re.findall(r'\b(feel|felt|feeling|emotion|realized|understand)\b', text_lower)) > 3:
            insights.append("🔍 You're showing strong self-awareness and reflection - this is beneficial for mental health")
        
        # Insight about relationships
        if 'friend' in text_lower or 'family' in text_lower or 'people' in text_lower:
            insights.append("👥 You're thinking about relationships - maintaining connections is important for wellbeing")
        
        # Insight about goals
        if any(w in text_lower for w in ['want', 'goal', 'plan', 'hope', 'future']):
            insights.append("🎯 You're thinking about your future - having goals promotes motivation and purpose")
        
        # Insight about stress
        if any(w in text_lower for w in ['stress', 'anxious', 'worried', 'overwhelm', 'pressure']):
            insights.append("😰 Stress indicators detected - consider stress management techniques like breathing exercises")
        
        # Insight about sleep/rest
        if 'sleep' in text_lower or 'tired' in text_lower or 'exhausted' in text_lower:
            insights.append("😴 Rest and sleep appear to be on your mind - prioritizing sleep supports mental health")
        
        # Insight about gratitude
        if any(w in text_lower for w in ['grateful', 'thankful', 'appreciate', 'blessed']):
            insights.append("🙏 Gratitude practice detected - this is associated with improved mental wellbeing")
        
        if not insights:
            insights.append("📝 Keep journaling regularly - consistent reflection supports mental health awareness")
        
        return insights
