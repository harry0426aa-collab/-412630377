def can_retry(retries_used: int, max_retries: int) -> bool:
    return retries_used < max_retries


def should_deliver(seq: int, expected_seq: int) -> bool:
    return seq == expected_seq
