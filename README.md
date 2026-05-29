# Project-2
# URL Shortener CLI

A Python command-line application that shortens long URLs into custom or randomly generated codes, allows users to store and manage links, and opens them directly in the browser.

## Overview

This project allows users to shorten long URLs into simple codes for easy access later.

The application stores URL mappings locally using a JSON file and tracks how many times each link is used.

The program also allows users to open shortened URLs directly from the command line and view usage statistics.

## Features

* Shorten long URLs into custom or random codes
* Open shortened URLs in the browser
* Store URLs permanently using JSON file
* Track number of visits per URL
* Display most visited URL
* Validate URLs before storing them
* Simple menu-driven CLI interface

## Technologies Used

* Python
* Requests Library
* JSON (for data storage)
* Webbrowser Module
* Random Module

## How It Works

1. User enters a long URL
2. The program validates the URL using an HTTP request
3. A short code is generated or provided by the user
4. The URL is stored in a JSON file
5. When the code is used:
   - The original URL is retrieved
   - The website opens in the browser
   - Visit count is updated

## Error Handling

The application handles common issues such as:

* Invalid URLs
* Non-existent websites
* Failed API requests
* Duplicate or existing short codes
* Empty or missing data file

## Learning Outcomes

This project helped practice:

* Working with APIs
* JSON data handling
* File persistence
* Error handling
* Object-Oriented Programming
* CLI application design

## Example Output

URL SHORTENER CLI

Short Code: abc123
URL: https://example.com
Views: 5

## Future Improvements

* Add web-based version using Flask or FastAPI
* Improve collision-free code generation
* Add user authentication system
* Build analytics dashboard
* Support custom domains for shortened URLs