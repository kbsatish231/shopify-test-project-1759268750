# we want to create a electronic format of picking the random person where the person does not belong to either themselves or their partner.

import random

# people is a list of dicts with id and partner_id
people = [
    {"id": 1, "partner_id": 2},
    {"id": 2, "partner_id": 1},
    {"id": 3, "partner_id": 4},
    {"id": 4, "partner_id": 3},
    {"id": 5, "partner_id": None},
    {"id": 6, "partner_id": None},
    {"id": 7, "partner_id": None},
    {"id": 8, "partner_id": None},
    {"id": 9, "partner_id": None},
    {"id": 10, "partner_id": None},
]


def find_valid_assignment(current_id, partner_id, all_ids, chosen_ids, max_attempts):
    """
    Find a valid assignment for a person that is not themselves or their partner.
    Returns the chosen ID or raises an exception if no valid assignment is found.
    """
    attempts = 0
    
    while attempts < max_attempts:
        attempts += 1
        available_ids = list(all_ids.difference(chosen_ids))
        
        if not available_ids:
            raise Exception("No available IDs to choose from")
            
        id_chosen = random.choice(available_ids)
        print(f"Attempt {attempts}: trying {id_chosen}")
        
        if (id_chosen != current_id) and (id_chosen != partner_id):
            return id_chosen
    
    raise Exception(f"Failed to find valid assignment after {max_attempts} attempts")


def pick_random_id(people, seed=None, max_attempts=10000):
    if seed is not None:
        random.seed(seed)

    # number of people
    n = len(people)  # number of employees

    if n < 2:
        raise Exception("There are less than 2 people")

    # get all the ids including the partner_id
    all_ids = [person["id"] for person in people]
    all_ids.extend([person["partner_id"] for person in people if person["partner_id"] is not None])
    all_ids = set(all_ids)

    output = []
    chosen_ids = set()

    for e, current_id in enumerate(all_ids):
        partner_id = people[e].get("partner_id")
        
        try:
            id_chosen = find_valid_assignment(current_id, partner_id, all_ids, chosen_ids, max_attempts)
            output.append((current_id, id_chosen))  # pair the id with the chosen id for the gift
            chosen_ids.add(id_chosen)
        except Exception as e:
            print(f"Error for person {current_id}: {e}")
            raise
            
    print('attempts taken: ', len(output))
    return output

print(pick_random_id(people))