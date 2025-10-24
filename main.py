def create_rail_fence(rail_fence_key: int, text_to_encrypt: str):
    rail_structure: list[list[str]] = [
        ["" for _ in text_to_encrypt] for _ in range(int(rail_fence_key))
    ]
    rail_fence_key_index = rail_fence_key - 1
    current_rail = 0
    is_direction_up: bool = True
    for index, char in enumerate(text_to_encrypt):
        rail_structure[current_rail][index] = char

        if current_rail >= rail_fence_key_index:
            is_direction_up = False
        elif current_rail == 0:
            is_direction_up = True

        current_rail += 1 if is_direction_up else -1
    return rail_structure


def get_encrypted_text(rail_structure: list[list[str]], rail_fence_key: int):
    encrypted_text = ""
    for rail in range(rail_fence_key):
        for char in rail_structure[rail]:
            encrypted_text += char
    return encrypted_text


def print_rails(rail_structure: list[list[str]]):
    for rail in rail_structure:
        print(rail)


def main():
    rail_fence_key = int(input("Enter the Rail Fence Cipher key (number of rails): "))
    text_to_encrypt = input("Enter the text to encrypt: ")

    rail_structure = create_rail_fence(rail_fence_key, text_to_encrypt)

    print_rails(rail_structure)
    encrypted_text = get_encrypted_text(rail_structure, rail_fence_key)
    print(encrypted_text)


main()
