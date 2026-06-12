#!/bin/bash
# Tradexa Django Assignment — GitHub Deployment Script

git init
git add .
git commit -m "feat: Tradexa Django multi-database assignment - complete implementation"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/tradexa-django-assignment.git
git push -u origin main

echo "✅ Done! Copy your GitHub repo URL and email it to: khushi@tradexa.co.in"
echo "Subject: Django Internship Assignment Submission — [Your Full Name]"
