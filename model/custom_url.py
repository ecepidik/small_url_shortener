import hashlib

class CustomUrl:
    def __init__(self, original_url, shortened_url=None):
        self.original_url = original_url
        self.shortened_url = shortened_url

    def generate_shortened_url(self):
        print(f'Generating a shortened url from original: {self.original_url}')
        self.shortened_url = CustomUrl.hash_to_short_string(self.original_url)

    @staticmethod
    def hash_to_short_string(input_string, length=8):
        """
        Generates a SHA-256 hash of a string and truncates it.
        The output length is the number of hexadecimal characters requested.
        """
        # Encode the string to bytes
        encoded_string = input_string.encode('utf-8')
        
        # Calculate the SHA-256 hash
        full_hash = hashlib.sha256(encoded_string).hexdigest()
        
        # Truncate to the desired length
        short_hash = full_hash[:length]
        
        return short_hash


