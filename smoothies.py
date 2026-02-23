import re

def extract_track_titles(file_path):
    """Extract track titles from file.txt"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Pattern to find all track titles (icy-title lines and initial audio info)
        # Look for lines with "icy-title:" or the initial audio description with artist/track name
        track_titles = []
        
        # Split content by lines
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Look for icy-title format
            if 'icy-title:' in line:
                # Extract everything after "icy-title:"
                title = line.split('icy-title:', 1)[1].strip()
                track_titles.append(title)
            
            # Also check for initial audio description (first few lines might contain track info)
            # Look for lines with artist and track name patterns
            elif i < 5 and (' - ' in line or 'mp3' in line.lower()):
                # Check if this looks like a track description
                if 'Jeff Lorber' in line or 'Santa Monica' in line:
                    # Extract just the artist and track info if possible
                    if ' - ' in line:
                        # Try to extract from lines like "● Audio --aid=1 (mp3 2ch 44100 Hz 192 kbps) File tags: icy-title: Jeff Lorber - Santa Monica Triangle"
                        # Actually, this is handled by icy-title above
                        pass
        
        # If no icy-title found, try to find any track-like patterns
        if not track_titles:
            # Look for artist - track pattern anywhere in the file
            pattern = r'([A-Za-z0-9\s]+)\s*-\s*([A-Za-z0-9\s]+)'
            matches = re.findall(pattern, content)
            for match in matches:
                artist, track = match
                title = f"{artist.strip()} - {track.strip()}"
                # Only add if it looks like a reasonable track title (not too short)
                if len(title) > 5 and 'KB' not in title and 'Cache' not in title:
                    track_titles.append(title)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_titles = []
        for title in track_titles:
            if title not in seen:
                seen.add(title)
                unique_titles.append(title)
        
        return unique_titles
    
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def save_titles_to_file(titles, output_file='tracks.txt'):
    """Save extracted track titles to a file"""
    if not titles:
        print("No track titles found.")
        return
    
    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            for title in titles:
                file.write(title + '\n')
        
        print(f"Found {len(titles)} track title(s). Saved to '{output_file}'")
        
    except Exception as e:
        print(f"Error saving to file: {e}")

def print_titles(titles):
    """Print extracted track titles"""
    if not titles:
        print("No track titles found.")
        return
    
    print(f"Found {len(titles)} track title(s):")
    print("-" * 40)
    for i, title in enumerate(titles, 1):
        print(f"{i}. {title}")

if __name__ == "__main__":
    input_file = "file.txt"
    
    # Extract track titles
    track_titles = extract_track_titles(input_file)
    
    # Print results
    print_titles(track_titles)
    
    # Save to file
    save_titles_to_file(track_titles)