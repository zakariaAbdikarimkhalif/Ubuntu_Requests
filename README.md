# Ubuntu Image Fetcher

A mindful Python tool for fetching and saving images from the web into a local directory.  
Inspired by Ubuntu’s principles of community, sharing, and respect.

---

## Features
-  Download one or more images from URLs
-  Creates a `Fetched_Images/` directory automatically
-  Graceful error handling for connection issues
-  Prevents downloading **non-image files**
-  Skips **duplicate images** using SHA-256 hash comparison
-  Generates a safe filename if none is provided
