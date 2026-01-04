import re
import os

def extract_emails(input_file, output_file):
    # Regular expression for matching email addresses
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    try:
        with open(input_file, 'r') as f:
            content = f.read()
            
        # Find all matches
        emails = re.findall(email_pattern, content)
        
        # Remove duplicates while preserving order (optional, but good)
        unique_emails = list(dict.fromkeys(emails))
        
        # Write results to output file
        with open(output_file, 'w') as f:
            for email in unique_emails:
                f.write(email + '\n')
        
        print(f"Successfully extracted {len(unique_emails)} unique emails to {output_file}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    input_path = os.path.join(script_dir, 'sample_data.txt')
    output_path = os.path.join(script_dir, 'extracted_emails.txt')
    
    extract_emails(input_path, output_path)
