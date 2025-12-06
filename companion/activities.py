# companion/activities.py

ACTIVITIES = {
    'Sadness': [
        {
            'title': 'Cognitive Reframing',
            'url_name': 'activity_placeholder',
            'user_description': 'A guided exercise to challenge and change negative thought patterns.',
            'ai_description': 'Helps the user identify, challenge, and reframe automatic negative thoughts (ANTs). Useful for tackling feelings of hopelessness, self-criticism, and pessimistic outlooks.',
            'tags': ['rumination', 'negative-thoughts', 'perspective-shift']
        },
        {
            'title': 'Behavioral Activation',
            'url_name': 'activity_placeholder',
            'user_description': 'A small, achievable task to break the cycle of inactivity and low mood.',
            'ai_description': 'Encourages the user to engage in simple, positive, or routine activities to counteract withdrawal, lethargy, and lack of motivation. The goal is to create positive momentum.',
            'tags': ['motivation', 'lethargy', 'inactivity', 'accomplishment']
        },
        {
            'title': 'Gratitude Journaling',
            'url_name': 'activity_placeholder',
            'user_description': 'Focus on three good things that happened today, no matter how small.',
            'ai_description': 'Shifts the user\'s focus away from negative experiences and towards positive ones, fostering gratitude. Effective for combating a pervasively negative outlook.',
            'tags': ['positive-focus', 'gratitude', 'perspective-shift']
        },
        {
            'title': 'Mindful Observation',
            'url_name': 'activity_placeholder',
            'user_description': 'Ground yourself in the present by focusing on a single object around you.',
            'ai_description': 'A grounding technique to pull the user out of overwhelming internal thoughts and into the present moment by focusing on sensory details. Helps interrupt rumination.',
            'tags': ['grounding', 'rumination', 'mindfulness', 'overwhelm']
        },
        {
            'title': 'Reach Out to a Friend',
            'url_name': 'activity_placeholder',
            'user_description': 'Connect with someone you trust, even with just a simple message.',
            'ai_description': 'Promotes social connection to combat feelings of loneliness and isolation, which are common with sadness and depression. Reinforces the user\'s support system.',
            'tags': ['loneliness', 'isolation', 'social-connection']
        },
        {
            'title': 'Listen to an Uplifting Playlist',
            'url_name': 'activity_placeholder',
            'user_description': 'Music can be a powerful tool to shift your emotional state.',
            'ai_description': 'Uses music as a form of mood regulation. Suggests creating or listening to a playlist of songs that the user associates with positive feelings or energy.',
            'tags': ['mood-boost', 'lethargy', 'positive-focus']
        },
        {
            'title': 'Watch a Comfort Movie or Show',
            'url_name': 'activity_placeholder',
            'user_description': 'Sometimes a familiar story is the best medicine for a heavy heart.',
            'ai_description': 'Provides a form of gentle distraction and emotional comfort. Familiar media can create a sense of safety and predictability, reducing immediate distress.',
            'tags': ['comfort', 'distraction', 'overwhelm', 'sadness']
        },
        {
            'title': 'Plan One Small, Enjoyable Thing',
            'url_name': 'activity_placeholder',
            'user_description': 'Give yourself something simple to look forward to tomorrow.',
            'ai_description': 'Helps re-introduce a sense of future-orientation and anticipation (looking forward to something). Fights against the feeling that things will never get better.',
            'tags': ['hopelessness', 'future-focus', 'motivation']
        }
    ],
    'Anxiety': [
        {
            'title': '5-4-3-2-1 Grounding',
            'url_name': 'activity_placeholder',
            'user_description': 'A sensory exercise to pull you out of anxious thoughts and into the present.',
            'ai_description': 'Engages all five senses to ground the user in their immediate environment, interrupting racing thoughts and panic spirals by focusing on external stimuli.',
            'tags': ['grounding', 'racing-thoughts', 'panic', 'overwhelm']
        },
        {
            'title': 'Box Breathing',
            'url_name': 'activity_placeholder',
            'user_description': 'A simple, powerful breathing technique to calm your nervous system.',
            'ai_description': 'A structured breathing exercise (inhale for 4, hold for 4, exhale for 4, hold for 4) that regulates the nervous system and reduces physical symptoms of anxiety like a rapid heart rate.',
            'tags': ['breathing', 'calm', 'physical-symptoms', 'panic']
        },
        {
            'title': 'Worry Journal',
            'url_name': 'activity_placeholder',
            'user_description': 'Write down your worries to get them out of your head and see them clearly.',
            'ai_description': 'The practice of externalizing anxious thoughts by writing them down. This helps the user to stop ruminating and allows for a more objective look at their worries.',
            'tags': ['rumination', 'racing-thoughts', 'worry', 'journaling']
        },
        {
            'title': 'Progressive Muscle Relaxation',
            'url_name': 'activity_placeholder',
            'user_description': 'Tense and then release muscle groups to relieve physical tension.',
            'ai_description': 'A technique that involves systematically tensing and relaxing different muscle groups in the body. It helps the user become aware of and release physical tension associated with anxiety.',
            'tags': ['physical-symptoms', 'tension-release', 'relaxation']
        },
        {
            'title': 'Challenge Anxious Thoughts',
            'url_name': 'activity_placeholder',
            'user_description': 'A guided exercise to question the reality of your anxious thoughts.',
            'ai_description': 'A cognitive exercise where the user is guided to examine the evidence for and against their anxious thoughts, helping to develop a more balanced perspective. Based on CBT principles.',
            'tags': ['negative-thoughts', 'worry', 'cognitive-restructuring']
        },
        {
            'title': 'Engage in a Hobby',
            'url_name': 'activity_placeholder',
            'user_description': 'Spend 15 minutes on a hobby you enjoy to distract and redirect your focus.',
            'ai_description': 'Encourages the user to engage in an absorbing activity that requires focus, serving as a healthy distraction from anxious thoughts and providing a sense of accomplishment.',
            'tags': ['distraction', 'positive-focus', 'hobby']
        },
        {
            'title': 'Mindful Walk',
            'url_name': 'activity_placeholder',
            'user_description': 'Take a short walk and focus entirely on the sights, sounds, and sensations.',
            'ai_description': 'Combines light physical activity with mindfulness. The user is prompted to pay close attention to their surroundings and bodily sensations, keeping them in the present moment.',
            'tags': ['mindfulness', 'grounding', 'physical-activity', 'overwhelm']
        },
        {
            'title': 'Create a Calm Playlist',
            'url_name': 'activity_placeholder',
            'user_description': 'Listen to music that you find soothing and relaxing.',
            'ai_description': 'Uses music as a tool to influence emotional state. The user is encouraged to listen to calming, ambient, or classical music to help soothe an activated nervous system.',
            'tags': ['calm', 'relaxation', 'mood-boost']
        }
    ],
    'Anger': [
        {
            'title': 'Take a Timeout',
            'url_name': 'activity_placeholder',
            'user_description': 'Step away from the situation for a few minutes to cool down.',
            'ai_description': 'Encourages the user to physically remove themselves from a triggering situation to de-escalate their anger and prevent impulsive reactions. It creates space for rational thought.',
            'tags': ['de-escalation', 'impulse-control', 'cool-down']
        },
        {
            'title': 'Deep Breathing',
            'url_name': 'activity_placeholder',
            'user_description': 'Slow, deep breaths can help lower your physiological arousal.',
            'ai_description': 'A simple breathing technique focused on slow, diaphragmatic breaths. This directly counters the body\'s "fight or flight" response associated with anger.',
            'tags': ['breathing', 'calm', 'de-escalation', 'physical-symptoms']
        },
        {
            'title': 'Physical Release',
            'url_name': 'activity_placeholder',
            'user_description': 'Channel your angry energy into a safe physical activity like a brisk walk.',
            'ai_description': 'Suggests a safe, healthy outlet for the physical energy that comes with anger, such as exercise, stretching, or punching a pillow. It helps to process the emotion without causing harm.',
            'tags': ['physical-release', 'energy-channeling', 'exercise']
        },
        {
            'title': 'Write an Angry Letter (Don\'t Send It)',
            'url_name': 'activity_placeholder',
            'user_description': 'Write down everything you\'re feeling without any filter. Then, discard it.',
            'ai_description': 'A cathartic exercise where the user can express their anger fully and honestly without social consequences. The act of writing helps in processing, and discarding the letter symbolizes letting go.',
            'tags': ['emotional-expression', 'processing', 'journaling', 'catharsis']
        },
        {
            'title': 'Use \'I\' Statements',
            'url_name': 'activity_placeholder',
            'user_description': 'Practice expressing your feelings without blaming others.',
            'ai_description': 'A communication technique that helps users express their feelings constructively. It focuses on the structure "I feel [emotion] when [situation] because [reason]," which reduces blame and improves communication.',
            'tags': ['communication', 'conflict-resolution', 'emotional-expression']
        },
        {
            'title': 'Shift Your Perspective',
            'url_name': 'activity_placeholder',
            'user_description': 'Try to see the situation from a different point of view.',
            'ai_description': 'A cognitive exercise to challenge the rigid, black-and-white thinking that often accompanies anger. It encourages looking for alternative explanations or interpretations of events.',
            'tags': ['perspective-shift', 'cognitive-restructuring', 'empathy']
        },
        {
            'title': 'Problem-Solving',
            'url_name': 'activity_placeholder',
            'user_description': 'Focus on what you can control and brainstorm a solution.',
            'ai_description': 'Shifts the user from an emotional state to a logical one. The activity guides the user to identify the problem causing the anger and think about actionable steps to address it.',
            'tags': ['problem-solving', 'control', 'solution-focus']
        },
        {
            'title': 'Listen to Calming Music',
            'url_name': 'activity_placeholder',
            'user_description': 'Put on some slow, relaxing music to help your mind and body calm down.',
            'ai_description': 'Uses music to lower physiological arousal. Slow-tempo, instrumental music can help slow the heart rate and promote a state of calm, countering the agitation of anger.',
            'tags': ['calm', 'de-escalation', 'relaxation', 'mood-boost']
        }
    ],
    'Stress': [
        {
            'title': 'Brain Dump',
            'url_name': 'activity_placeholder',
            'user_description': 'Write down everything on your mind to clear your head.',
            'ai_description': 'A journaling technique where the user writes down all their tasks, worries, and thoughts without structure. This helps to reduce mental clutter and the feeling of being overwhelmed.',
            'tags': ['overwhelm', 'mental-clarity', 'journaling', 'task-management']
        },
        {
            'title': 'To-Do List Breakdown',
            'url_name': 'activity_placeholder',
            'user_description': 'Break one large task into small, manageable steps.',
            'ai_description': 'A practical technique to combat procrastination and feelings of being overwhelmed by a large project. It helps the user regain a sense of control and makes starting easier.',
            'tags': ['task-management', 'procrastination', 'overwhelm', 'control']
        },
        {
            'title': '5-Minute Meditation',
            'url_name': 'activity_placeholder',
            'user_description': 'A short, guided meditation to pause and reset your mind.',
            'ai_description': 'A brief mindfulness practice that helps interrupt the stress cycle. It guides the user to focus on their breath and body, providing a quick mental break.',
            'tags': ['meditation', 'mindfulness', 'relaxation', 'reset']
        },
        {
            'title': 'Take a Short Walk',
            'url_name': 'activity_placeholder',
            'user_description': 'Step away from your desk and move your body for a few minutes.',
            'ai_description': 'Combines physical activity and a change of scenery to reduce stress hormones. It provides a mental break and can help improve focus upon returning to a task.',
            'tags': ['physical-activity', 'break', 'mental-clarity', 'reset']
        },
        {
            'title': 'Listen to Ambient Sounds',
            'url_name': 'activity_placeholder',
            'user_description': 'Play calming nature sounds like rain or a forest to reduce stress.',
            'ai_description': 'Uses soundscapes to create a calming atmosphere. Natural sounds can help lower cortisol levels and mask distracting, stressful noises in the environment.',
            'tags': ['relaxation', 'calm', 'focus', 'auditory']
        },
        {
            'title': 'Mindful Stretching',
            'url_name': 'activity_placeholder',
            'user_description': 'Gently stretch your body while paying attention to your muscles.',
            'ai_description': 'A practice that connects mind and body. It helps to release physical tension stored in the muscles due to stress, while the mindful focus keeps the user in the present.',
            'tags': ['physical-symptoms', 'tension-release', 'mindfulness', 'body-scan']
        },
        {
            'title': 'Progressive Muscle Relaxation',
            'url_name': 'activity_placeholder',
            'user_description': 'Tense and then release muscle groups to relieve physical tension.',
            'ai_description': 'A technique that involves systematically tensing and relaxing different muscle groups in the body. It helps the user become aware of and release physical tension associated with stress.',
            'tags': ['physical-symptoms', 'tension-release', 'relaxation']
        },
        {
            'title': 'Digital Detox',
            'url_name': 'activity_placeholder',
            'user_description': 'Disconnect from all screens for 15 minutes.',
            'ai_description': 'Encourages the user to take a break from the constant stimulation of screens, which can be a major source of stress. It allows the mind to rest and reset.',
            'tags': ['digital-detox', 'overstimulation', 'break', 'reset']
        }
    ],
    'Happy/Neutral': [
        {
            'title': 'Savoring the Moment',
            'url_name': 'activity_placeholder',
            'user_description': 'Take a minute to fully experience and appreciate a positive feeling.',
            'ai_description': 'A mindfulness technique focused on positive experiences. It involves intentionally paying attention to and appreciating a pleasant moment, which can prolong and deepen positive feelings.',
            'tags': ['mindfulness', 'positive-reinforcement', 'savoring', 'gratitude']
        },
        {
            'title': 'Three Good Things',
            'url_name': 'activity_placeholder',
            'user_description': 'Write down three things that went well today and your role in them.',
            'ai_description': 'A classic positive psychology exercise. It trains the brain to notice positive events and recognize one\'s own agency, boosting feelings of happiness and competence.',
            'tags': ['gratitude', 'positive-focus', 'journaling', 'self-reflection']
        },
        {
            'title': 'Plan a Future Activity',
            'url_name': 'activity_placeholder',
            'user_description': 'Plan something enjoyable to look forward to, big or small.',
            'ai_description': 'Leverages the power of anticipation. The act of planning a pleasant event can create positive feelings in the present and provides something to look forward to.',
            'tags': ['future-focus', 'anticipation', 'planning', 'positive-reinforcement']
        },
        {
            'title': 'Creative Expression',
            'url_name': 'activity_placeholder',
            'user_description': 'Spend some time drawing, doodling, writing, or playing music.',
            'ai_description': 'Encourages engaging in a creative hobby as a form of self-expression and flow. It can be a meditative and rewarding way to spend time, enhancing a positive mood.',
            'tags': ['creativity', 'hobby', 'self-expression', 'flow']
        },
        {
            'title': 'Learn Something New',
            'url_name': 'activity_placeholder',
            'user_description': 'Watch a short documentary or read an interesting article.',
            'ai_description': 'Promotes curiosity and personal growth. Learning can provide a sense of accomplishment and engagement, which contributes to overall well-being.',
            'tags': ['learning', 'curiosity', 'growth', 'engagement']
        },
        {
            'title': 'Tidy Your Space',
            'url_name': 'activity_placeholder',
            'user_description': 'Organize a small area, like your desk or a drawer.',
            'ai_description': 'The act of creating order in one\'s physical environment can lead to a sense of mental clarity and accomplishment. It is a simple, tangible way to exert positive control.',
            'tags': ['accomplishment', 'control', 'organization', 'mental-clarity']
        },
        {
            'title': 'Reach Out and Connect',
            'url_name': 'activity_placeholder',
            'user_description': 'Send a positive message to a friend or family member.',
            'ai_description': 'Strengthens social bonds through positive interaction. Proactively reaching out to others can boost one\'s own happiness as well as the recipient\'s.',
            'tags': ['social-connection', 'gratitude', 'kindness']
        },
        {
            'title': 'Mindful Stretching',
            'url_name': 'activity_placeholder',
            'user_description': 'Connect with your body through some gentle, mindful stretches.',
            'ai_description': 'A gentle way to engage with the body and practice mindfulness. It can improve physical well-being and provide a calm transition between activities or at the start/end of the day.',
            'tags': ['mindfulness', 'body-scan', 'relaxation', 'physical-activity']
        }
    ]
}