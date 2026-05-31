"""
Management command to seed the database with sample categories and articles.
Creates 5 categories and 20 sample articles.
"""

from django.core.management.base import BaseCommand
from blog.models import Category, Article


class Command(BaseCommand):
    help = 'Seeds the database with 5 categories and 20 sample articles'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...\n')

        # ── Categories ───────────────────────────────────────────────────
        categories_data = [
            'Technology',
            'Lifestyle',
            'Education',
            'Health',
            'Travel',
        ]

        categories = []
        for name in categories_data:
            category, created = Category.objects.get_or_create(name=name)
            categories.append(category)
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  {status}: Category "{name}"')

        # ── Articles ─────────────────────────────────────────────────────
        articles_data = [
            {
                'title': 'Getting Started with Django 5',
                'content': '<p>Django 5 is the latest version of the popular Python web framework. It comes with many exciting new features including improved form rendering, database-generated model fields, and simplified templates for filter expressions.</p><h3>What\'s New in Django 5?</h3><p>Django 5 introduces several key improvements:</p><ul><li>Form field rendering improvements</li><li>Database-computed default values</li><li>Simplified templates for filter expressions</li><li>Improved accessibility support</li></ul><p>This guide will walk you through setting up your first Django 5 project and exploring these new features.</p>',
                'category': categories[0],
            },
            {
                'title': 'Understanding Python Decorators',
                'content': '<p>Python decorators are a powerful feature that allows you to modify the behavior of functions or classes. They are one of the most elegant features of Python.</p><h3>What is a Decorator?</h3><p>A decorator is essentially a function that takes another function as an argument and extends its behavior without explicitly modifying it.</p><p>Decorators use the <code>@</code> syntax and are placed before the function definition.</p><h3>Common Use Cases</h3><ul><li>Logging</li><li>Authentication</li><li>Caching</li><li>Rate limiting</li></ul>',
                'category': categories[0],
            },
            {
                'title': 'Building REST APIs with Django REST Framework',
                'content': '<p>Django REST Framework (DRF) is a powerful toolkit for building Web APIs. It provides a set of tools and patterns for creating RESTful services.</p><h3>Key Features</h3><ul><li>Serialization that supports both ORM and non-ORM data sources</li><li>Authentication policies including OAuth1a and OAuth2</li><li>Customizable views and viewsets</li><li>Browsable API for development</li></ul><p>In this article, we\'ll build a complete REST API from scratch using DRF.</p>',
                'category': categories[0],
            },
            {
                'title': 'Introduction to Machine Learning with Python',
                'content': '<p>Machine Learning is transforming industries worldwide. Python has become the go-to language for ML due to its rich ecosystem of libraries.</p><h3>Popular ML Libraries</h3><ul><li><strong>scikit-learn</strong> - Simple and efficient tools for data analysis</li><li><strong>TensorFlow</strong> - End-to-end open source platform</li><li><strong>PyTorch</strong> - An open source machine learning framework</li></ul><p>This beginner-friendly guide will help you understand the fundamentals of machine learning.</p>',
                'category': categories[0],
            },
            {
                'title': 'Minimalist Living: A Complete Guide',
                'content': '<p>Minimalism is more than just decluttering your home. It\'s a lifestyle choice that focuses on what truly matters.</p><h3>Benefits of Minimalist Living</h3><ul><li>Less stress and anxiety</li><li>More time and freedom</li><li>Better financial health</li><li>Environmental consciousness</li></ul><p>Start your minimalist journey today by evaluating what truly adds value to your life.</p>',
                'category': categories[1],
            },
            {
                'title': 'Morning Routines of Successful People',
                'content': '<p>The way you start your morning sets the tone for the entire day. Many successful people attribute their achievements to consistent morning routines.</p><h3>Common Morning Habits</h3><ul><li>Wake up early (5-6 AM)</li><li>Exercise or meditation</li><li>Healthy breakfast</li><li>Planning the day ahead</li><li>Reading or learning</li></ul><p>Building a morning routine takes discipline, but the rewards are worth it.</p>',
                'category': categories[1],
            },
            {
                'title': 'The Art of Productive Remote Work',
                'content': '<p>Remote work has become the new normal for many professionals. But staying productive outside the office requires discipline and the right strategies.</p><h3>Tips for Remote Work Productivity</h3><ul><li>Create a dedicated workspace</li><li>Set clear boundaries</li><li>Use time-blocking techniques</li><li>Take regular breaks</li><li>Stay connected with your team</li></ul><p>With the right approach, remote work can be even more productive than office work.</p>',
                'category': categories[1],
            },
            {
                'title': 'Digital Detox: Reclaiming Your Time',
                'content': '<p>In an age of constant connectivity, taking time away from screens has become essential for mental health.</p><h3>Signs You Need a Digital Detox</h3><ul><li>Checking your phone first thing in the morning</li><li>Feeling anxious without your devices</li><li>Poor sleep quality</li><li>Difficulty focusing on tasks</li></ul><p>Try implementing screen-free hours in your daily routine to improve your well-being.</p>',
                'category': categories[1],
            },
            {
                'title': 'Effective Learning Techniques for Students',
                'content': '<p>Not all study methods are created equal. Research has shown that certain techniques are far more effective than others.</p><h3>Proven Learning Techniques</h3><ul><li><strong>Spaced Repetition</strong> - Reviewing material at increasing intervals</li><li><strong>Active Recall</strong> - Testing yourself instead of re-reading</li><li><strong>Feynman Technique</strong> - Teaching concepts in simple terms</li><li><strong>Pomodoro Technique</strong> - Focused study in 25-minute intervals</li></ul><p>Implement these techniques to dramatically improve your learning outcomes.</p>',
                'category': categories[2],
            },
            {
                'title': 'The Future of Online Education',
                'content': '<p>Online education has evolved significantly in recent years. The pandemic accelerated the adoption of digital learning platforms.</p><h3>Trends in Online Education</h3><ul><li>AI-powered personalized learning</li><li>Micro-credentials and nano-degrees</li><li>Virtual reality classrooms</li><li>Gamification of learning</li></ul><p>The future of education is hybrid, combining the best of online and in-person learning.</p>',
                'category': categories[2],
            },
            {
                'title': 'Learning to Code: A Beginner\'s Roadmap',
                'content': '<p>Learning to code can seem overwhelming at first, but with the right roadmap, anyone can become a programmer.</p><h3>Step-by-Step Guide</h3><ol><li>Choose a programming language (Python recommended)</li><li>Learn the fundamentals</li><li>Build small projects</li><li>Learn version control (Git)</li><li>Build a portfolio</li></ol><p>Remember, consistency is key. Code a little every day, and you\'ll be amazed at your progress.</p>',
                'category': categories[2],
            },
            {
                'title': 'Critical Thinking in the Digital Age',
                'content': '<p>In an era of information overload, critical thinking has become more important than ever.</p><h3>How to Develop Critical Thinking</h3><ul><li>Question assumptions</li><li>Evaluate evidence objectively</li><li>Consider multiple perspectives</li><li>Identify biases in information</li></ul><p>Strong critical thinking skills help you navigate the complex information landscape of the modern world.</p>',
                'category': categories[2],
            },
            {
                'title': 'Nutrition Basics: Eating for Energy',
                'content': '<p>What you eat directly impacts your energy levels and overall well-being. Understanding nutrition basics can transform your daily life.</p><h3>Key Nutritional Principles</h3><ul><li>Balance macronutrients (proteins, carbs, fats)</li><li>Eat whole, unprocessed foods</li><li>Stay hydrated</li><li>Eat at regular intervals</li></ul><p>Small changes in your diet can lead to significant improvements in your energy and health.</p>',
                'category': categories[3],
            },
            {
                'title': 'The Science of Sleep and Recovery',
                'content': '<p>Sleep is one of the most important factors in maintaining good health. Yet many people don\'t get enough quality sleep.</p><h3>Tips for Better Sleep</h3><ul><li>Maintain a consistent sleep schedule</li><li>Create a dark, cool sleeping environment</li><li>Avoid screens before bedtime</li><li>Limit caffeine after noon</li><li>Exercise regularly (but not before bed)</li></ul><p>Prioritizing sleep can improve your cognitive function, mood, and overall health.</p>',
                'category': categories[3],
            },
            {
                'title': 'Mental Health Awareness: Breaking the Stigma',
                'content': '<p>Mental health is just as important as physical health, yet it often doesn\'t receive the same attention.</p><h3>Ways to Support Mental Health</h3><ul><li>Practice mindfulness and meditation</li><li>Maintain social connections</li><li>Exercise regularly</li><li>Seek professional help when needed</li><li>Practice self-compassion</li></ul><p>Open conversations about mental health help break the stigma and encourage people to seek help.</p>',
                'category': categories[3],
            },
            {
                'title': 'Home Workout Guide: No Equipment Needed',
                'content': '<p>You don\'t need a gym membership to stay fit. Effective workouts can be done at home with no equipment.</p><h3>Bodyweight Exercises</h3><ul><li>Push-ups (chest, shoulders, triceps)</li><li>Squats (legs, glutes)</li><li>Planks (core)</li><li>Burpees (full body)</li><li>Mountain climbers (cardio, core)</li></ul><p>Start with 3 sets of 10-15 reps for each exercise. Consistency is more important than intensity.</p>',
                'category': categories[3],
            },
            {
                'title': 'Backpacking Through Southeast Asia',
                'content': '<p>Southeast Asia is one of the most popular backpacking destinations in the world. With its rich culture, stunning landscapes, and affordable prices, it\'s a paradise for travelers.</p><h3>Must-Visit Countries</h3><ul><li><strong>Thailand</strong> - Temples, beaches, and street food</li><li><strong>Vietnam</strong> - Ha Long Bay and bustling cities</li><li><strong>Indonesia</strong> - Bali\'s beauty and cultural richness</li><li><strong>Cambodia</strong> - Angkor Wat and history</li></ul><p>Budget approximately $30-50 per day for a comfortable backpacking experience.</p>',
                'category': categories[4],
            },
            {
                'title': 'Hidden Gems of Europe',
                'content': '<p>While Paris and Rome are incredible, Europe has countless lesser-known destinations that deserve your attention.</p><h3>Underrated European Destinations</h3><ul><li><strong>Porto, Portugal</strong> - Wine, tiles, and riverside charm</li><li><strong>Ljubljana, Slovenia</strong> - Green capital with a dragon bridge</li><li><strong>Ghent, Belgium</strong> - Medieval architecture without the crowds</li><li><strong>Kotor, Montenegro</strong> - Fjord-like bay and old town</li></ul><p>These hidden gems offer authentic experiences without the tourist crowds.</p>',
                'category': categories[4],
            },
            {
                'title': 'Solo Travel Tips for First-Timers',
                'content': '<p>Solo travel can be one of the most rewarding experiences in life. It pushes you out of your comfort zone and builds confidence.</p><h3>Essential Tips</h3><ul><li>Start with a safe, tourist-friendly destination</li><li>Stay in hostels to meet other travelers</li><li>Share your itinerary with someone at home</li><li>Trust your instincts</li><li>Be open to new experiences</li></ul><p>Solo travel teaches you self-reliance and gives you the freedom to explore on your own terms.</p>',
                'category': categories[4],
            },
            {
                'title': 'Sustainable Travel: How to Explore Responsibly',
                'content': '<p>As travelers, we have a responsibility to minimize our impact on the places we visit. Sustainable travel is about making conscious choices.</p><h3>Sustainable Travel Practices</h3><ul><li>Choose eco-friendly accommodations</li><li>Support local businesses</li><li>Reduce plastic waste</li><li>Respect local cultures and customs</li><li>Offset your carbon footprint</li></ul><p>By traveling responsibly, we can help preserve destinations for future generations.</p>',
                'category': categories[4],
            },
        ]

        for data in articles_data:
            article, created = Article.objects.get_or_create(
                title=data['title'],
                defaults={
                    'content': data['content'],
                    'category': data['category'],
                }
            )
            status = 'Created' if created else 'Exists'
            self.stdout.write(f'  {status}: Article "{data["title"]}"')

        self.stdout.write(self.style.SUCCESS(
            f'\nDone! {Category.objects.count()} categories, {Article.objects.count()} articles in database.'
        ))
