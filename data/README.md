# Data Directory

## Purpose
This directory is used to store images that will be posted as comments on Twitter.

## Usage
1. Place your image files (JPG, PNG, or GIF) in this directory
2. Update the `image_path` in `config.json` to point to your image file

## Example
If you have an image named `my_comment.jpg` in this folder:
```json
{
  "image_path": "data/my_comment.jpg"
}
```

## Supported Formats
- ✅ JPEG/JPG
- ✅ PNG
- ✅ GIF

## Size Recommendations
- Maximum: 5MB
- Recommended: < 2MB for faster uploads

## Example Files
Place your image files here. Example:
- data/comment_image.jpg
- data/meme.png
- data/reaction.gif
