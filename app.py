import os
import base64
import uuid
from flask import Flask, render_template, request, jsonify, send_file
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Store generated images temporarily
generated_images = {}

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash-image-preview')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        message = request.form.get('message', '')
        image_file = request.files.get('image')
        
        if not message and not image_file:
            return jsonify({'error': 'Please provide a message or upload an image'}), 400
        
        # Prepare content for Gemini
        parts = []
        
        if message:
            parts.append({"text": message})
        
        if image_file:
            # Read image data
            image_data = image_file.read()
            
            # Create image part for Gemini
            image_part = {
                "mime_type": image_file.content_type,
                "data": base64.b64encode(image_data).decode('utf-8')
            }
            parts.append({"inline_data": image_part})
        
        # Generate response using Gemini
        response = model.generate_content(parts)
        
        print(f"DEBUG: Response type: {type(response)}")
        print(f"DEBUG: Response has candidates: {hasattr(response, 'candidates')}")
        if hasattr(response, 'candidates'):
            print(f"DEBUG: Number of candidates: {len(response.candidates)}")
        
        # Handle different response types (text vs image)
        response_data = {'success': True}
        
        # Check if response contains generated images first
        has_image = False
        if hasattr(response, 'candidates') and response.candidates:
            candidate = response.candidates[0]
            print(f"DEBUG: Candidate has content: {hasattr(candidate, 'content')}")
            if hasattr(candidate, 'content') and candidate.content.parts:
                print(f"DEBUG: Number of parts: {len(candidate.content.parts)}")
                for i, part in enumerate(candidate.content.parts):
                    print(f"DEBUG: Part {i} has inline_data: {hasattr(part, 'inline_data')}")
                    print(f"DEBUG: Part {i} type: {type(part)}")
                    print(f"DEBUG: Part {i} attributes: {dir(part)}")
                    
                    if hasattr(part, 'inline_data'):
                        # Check if this part has actual image data
                        image_bytes = part.inline_data.data
                        mime_type = part.inline_data.mime_type
                        
                        print(f"DEBUG: Found part with inline_data - mime: {mime_type}, data length: {len(image_bytes) if image_bytes else 'None'}")
                        
                        # Skip empty or invalid image data
                        if not image_bytes or not mime_type or len(image_bytes) == 0:
                            print(f"DEBUG: Skipping empty image data")
                            continue
                        
                        print(f"DEBUG: Valid image found! Type: {type(image_bytes)}, mime: {mime_type}, length: {len(image_bytes)}")
                        
                        # Generate unique ID for image
                        image_id = str(uuid.uuid4())
                        
                        # Store raw image data for download
                        generated_images[image_id] = {
                            'data': image_bytes,
                            'mime_type': mime_type
                        }
                        
                        # Convert to base64 for display
                        if isinstance(image_bytes, bytes):
                            image_data = base64.b64encode(image_bytes).decode('utf-8')
                        else:
                            image_data = str(image_bytes)
                        
                        print(f"DEBUG: Base64 data length: {len(image_data)}")
                        
                        response_data['image'] = {
                            'data': image_data,
                            'mime_type': mime_type,
                            'image_id': image_id
                        }
                        response_data['response'] = "Image generated successfully!"
                        has_image = True
                        break
        
        # Only try to get text if we don't have an image
        if not has_image:
            try:
                if hasattr(response, 'text') and response.text:
                    response_data['response'] = response.text
                else:
                    response_data['response'] = "I received your message but couldn't generate a text response."
            except Exception:
                response_data['response'] = "I received your message but couldn't generate a text response."
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({
            'error': f'Error processing request: {str(e)}',
            'success': False
        }), 500

@app.route('/download/<image_id>')
def download_image(image_id):
    try:
        if image_id not in generated_images:
            return jsonify({'error': 'Image not found'}), 404
        
        image_info = generated_images[image_id]
        
        # Create temp file
        import tempfile
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
            tmp_file.write(image_info['data'])
            temp_path = tmp_file.name
        
        return send_file(
            temp_path,
            as_attachment=True,
            download_name=f'generated_image_{image_id[:8]}.png',
            mimetype=image_info['mime_type']
        )
    
    except Exception as e:
        return jsonify({'error': f'Error downloading image: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)