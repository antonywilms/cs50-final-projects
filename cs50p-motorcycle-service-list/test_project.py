from project import get_input, check_if_maintenance, remove_items
import pytest


def test_get_input():
    """Test if the function only accepts numbers as input
    and exits if the input is not a number.
    """
    assert get_input("36000", "30000") == (36000, 30000)
    with pytest.raises(SystemExit):
        get_input("test", "30000")
    with pytest.raises(SystemExit):
        get_input("test", "abcd")


def test_check_if_maintenance():
    """Returns True if the item needs to be included on the list and false
    if it doesn't
    """
    assert (
        check_if_maintenance(
            7000,
            5000,
            {"Item": "Engine oil", "Operation": "Replace", "Interval": "6000"},
        )
        == True
    )
    assert (
        check_if_maintenance(
            7000,
            5000,
            {"Item": "Fuel line", "Operation": "Verify", "Interval": "12000"},
        )
        == False
    )
    assert (
        check_if_maintenance(
            38000,
            37000,
            {
                "Item": "Transmission chain",
                "Operation": "Verify, adjust and lubricate",
                "Interval": "1000",
            },
        )
        == True
    )
    assert (
        check_if_maintenance(
            38000,
            37000,
            {"Item": "Brake pad", "Operation": "Verify", "Interval": "6000"},
        )
        == False
    )


def test_remove_items():
    """Test the remove_items function, where it takes a list of items and
    remove the specified items from the list
    """
    items = [
        {"Index": "1", "Item": "Engine oil", "Operation": "Replace"},
        {"Index": "2", "Item": "Engine oil filter", "Operation": "Replace"},
        {
            "Index": "3",
            "Item": "Transmission chain",
            "Operation": "Verify, adjust and lubricate",
        },
        {"Index": "4", "Item": "Brake fluid", "Operation": "Verify and top up"},
        {"Index": "5", "Item": "Brake pad", "Operation": "Verify"},
        {"Index": "6", "Item": "Clutch system", "Operation": "Verify"},
    ]
    index = ["1", "2"]
    assert remove_items(items, index) == [
        {
            "Index": "3",
            "Item": "Transmission chain",
            "Operation": "Verify, adjust and lubricate",
        },
        {"Index": "4", "Item": "Brake fluid", "Operation": "Verify and top up"},
        {"Index": "5", "Item": "Brake pad", "Operation": "Verify"},
        {"Index": "6", "Item": "Clutch system", "Operation": "Verify"},
    ]

    items = [
        {"Index": "1", "Item": "Fuel line", "Operation": "Verify"},
        {"Index": "2", "Item": "Throttle operation", "Operation": "Verify and adjust"},
        {"Index": "3", "Item": "Air filter", "Operation": "Replace"},
        {"Index": "4", "Item": "Engine oil", "Operation": "Replace"},
        {"Index": "5", "Item": "Engine oil filter", "Operation": "Replace"},
        {
            "Index": "6",
            "Item": "Radiator cooling liquid",
            "Operation": "Verify and top up",
        },
        {"Index": "7", "Item": "Radiator cooling liquid", "Operation": "Replace"},
        {"Index": "8", "Item": "Cooling system", "Operation": "Verify"},
        {"Index": "9", "Item": "Secondary air supply system", "Operation": "Verify"},
        {
            "Index": "10",
            "Item": "Transmission chain",
            "Operation": "Verify, adjust and lubricate",
        },
        {"Index": "11", "Item": "Transmission chain guide", "Operation": "Verify"},
        {"Index": "12", "Item": "Brake fluid", "Operation": "Verify and top up"},
        {"Index": "13", "Item": "Brake fluid", "Operation": "Replace"},
        {"Index": "14", "Item": "Brake pad", "Operation": "Verify"},
        {"Index": "15", "Item": "Brake light switch", "Operation": "Verify and adjust"},
        {"Index": "16", "Item": "Headlight beam", "Operation": "Adjust"},
        {"Index": "17", "Item": "Clutch system", "Operation": "Verify"},
        {"Index": "18", "Item": "Suspension", "Operation": "Verify"},
        {
            "Index": "19",
            "Item": "Nuts, bolts and fixings",
            "Operation": "Verify and torque",
        },
        {"Index": "20", "Item": "Wheel/Tires", "Operation": "Verify"},
        {
            "Index": "21",
            "Item": "Steering column bearing",
            "Operation": "Verify, adjust and lubricate",
        },
    ]
    index = ["2", "3", "5", "8", "15", "19", "20"]
    assert remove_items(items, index) == [
        {"Index": "1", "Item": "Fuel line", "Operation": "Verify"},
        {"Index": "4", "Item": "Engine oil", "Operation": "Replace"},
        {
            "Index": "6",
            "Item": "Radiator cooling liquid",
            "Operation": "Verify and top up",
        },
        {"Index": "7", "Item": "Radiator cooling liquid", "Operation": "Replace"},
        {"Index": "9", "Item": "Secondary air supply system", "Operation": "Verify"},
        {
            "Index": "10",
            "Item": "Transmission chain",
            "Operation": "Verify, adjust and lubricate",
        },
        {"Index": "11", "Item": "Transmission chain guide", "Operation": "Verify"},
        {"Index": "12", "Item": "Brake fluid", "Operation": "Verify and top up"},
        {"Index": "13", "Item": "Brake fluid", "Operation": "Replace"},
        {"Index": "14", "Item": "Brake pad", "Operation": "Verify"},
        {"Index": "16", "Item": "Headlight beam", "Operation": "Adjust"},
        {"Index": "17", "Item": "Clutch system", "Operation": "Verify"},
        {"Index": "18", "Item": "Suspension", "Operation": "Verify"},
        {
            "Index": "21",
            "Item": "Steering column bearing",
            "Operation": "Verify, adjust and lubricate",
        },
    ]
