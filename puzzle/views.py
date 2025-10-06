from django.shortcuts import render
from .forms import PuzzleForm
import random
import math

def puzzle_view(request):
    result = None
    
    if request.method == 'POST':
        form = PuzzleForm(request.POST)
        if form.is_valid():
            number = form.cleaned_data['number']
            text = form.cleaned_data['text']
            
            # Number Puzzle Logic
            if number % 2 == 0:
                number_result = f"The number {number} is even. Its square root is {math.sqrt(number):.2f}."
            else:
                number_result = f"The number {number} is odd. Its cube is {number ** 3}."
            
            # Text Puzzle Logic - Binary Conversion
            binary = ' '.join(format(ord(char), '08b') for char in text)
            
            # Count vowels
            vowels = 'aeiouAEIOU'
            vowel_count = sum(1 for char in text if char in vowels)
            
            # Treasure Hunt Simulation - Binary Search Algorithm (max 7 tries for 1-100)
            secret_number = random.randint(1, 100)
            attempts = []
            low = 1
            high = 100
            attempt_count = 0
            found = False
            
            while attempt_count < 5 and low <= high:
                attempt_count += 1
                # Binary search: guess the middle
                guess = (low + high) // 2
                
                if guess == secret_number:
                    attempts.append(f"Attempt {attempt_count}: {guess} (Correct!)")
                    found = True
                    break
                elif guess > secret_number:
                    attempts.append(f"Attempt {attempt_count}: {guess} (Too high!)")
                    high = guess - 1
                else:
                    attempts.append(f"Attempt {attempt_count}: {guess} (Too low!)")
                    low = guess + 1
            
            # Determine win or lose
            if found:
                treasure_message = f"🎉 You found the treasure in {attempt_count} attempts! YOU WIN!"
                win_status = True
            else:
                treasure_message = f"😞 Failed to find the treasure in 5 attempts. YOU LOSE! The secret number was {secret_number}."
                win_status = False
            
            result = {
                'number_result': number_result,
                'binary': binary,
                'vowel_count': vowel_count,
                'secret_number': secret_number,
                'attempts': attempts,
                'treasure_message': treasure_message,
                'win_status': win_status
            }
    else:
        form = PuzzleForm()
    
    return render(request, 'puzzle/index.html', {'form': form, 'result': result})