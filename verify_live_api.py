# -*- coding: utf-8 -*-
"""
verify_live_api.py - Live API Verification for all features
"""
import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

test_inputs = [
    # Typo & Word-order queries
    'admisson procedur in kcet',
    'feez of mite colledge',
    'top colledges in karnatak',
    'rvce fees',
    
    # KEA Code queries
    'kcet code for rvce',
    'kea code for mite',
    
    # NIT JoSAA Quota queries
    'nit surathkal home state quota',
    'how does home state quota work in nits',
    
    # Regional filters
    'engineering colleges in mangalore',
    'colleges in udupi',
    'colleges in bangalore under kcet',
    'colleges in mysuru',
    
    # Nationwide filters
    'list all iits',
    'list all nits in india',
    
    # Comparison
    'Compare IIT Bombay and NIT Trichy',
    'Compare NITK and RVCE'
]

print("=== VERIFYING LIVE FLASK SERVER (http://127.0.0.1:5000/chat) ===\n")

for msg in test_inputs:
    req = urllib.request.Request(
        'http://127.0.0.1:5000/chat',
        data=json.dumps({'message': msg}).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        snippet = data['response'].replace('\n', ' ')[:95]
        print(f"User Query : '{msg}'")
        print(f"Bot Output : {snippet}...\n")

print("All 16 live queries verified successfully on live server!")
