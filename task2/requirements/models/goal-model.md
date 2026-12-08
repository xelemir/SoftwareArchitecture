# Goal model
## Goal model graphic
![goal model for MealSwipe](goalModel.svg)

## List of goals (incl. IDs)
- G-XX: Goal
- QG-XX: Softgoal/Quality goal
- T-XX: (Goal) Task

|ID|Goal|Actor|
|--|--|--|
|G-01|Meal plan|User|
|G-02|Shopping list|User|
|G-03|Shopping planning|User|
|G-04|Provide recipe data|Recipe catalog|
|G-05|User account|MealSwipe|
|G-06|Provide item price data|Price database|
|QG-01|Easy/enjoyable meal selection|User|
|QG-02|Provide varying/healthy meal plan|User|
|QG-03|Reduce meal planning time|User|
|QG-04|Respect dietary restrictions|MealSwipe|
|QG-05|Stay within budget|MealSwipe|
|T-01|Enter preferences|User|
|T-02|Create a meal plan|
|T-03|Select meals|User|
|T-04|Create a shopping list|MealSwipe|
|T-05|Register/Login|User|

## Goal Model piStar Code
[piStar](https://github.com/jhcp/piStar)
### Usage
(The hosted version is down)
1. Clone Repo
2. Open `tool/index.html`

### Code
```piStar
{
  "actors": [
    {
      "id": "cf6354fc-7456-4447-b45b-4aeb1d8c82ef",
      "text": "Price database",
      "type": "istar.Actor",
      "x": 778,
      "y": 500,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "a641ea18-585c-477d-b750-47f9a6f18e1c",
          "text": "Provide item price data",
          "type": "istar.Goal",
          "x": 851,
          "y": 551,
          "customProperties": {
            "Description": ""
          }
        }
      ]
    },
    {
      "id": "7f104549-2849-4b57-8f7a-c462a374481a",
      "text": "User",
      "type": "istar.Actor",
      "x": 110,
      "y": 40,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "76f7ad3e-45fa-4156-9e34-269e7e07722d",
          "text": "Easy/Enjoyable meal selection",
          "type": "istar.Quality",
          "x": 183,
          "y": 54,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
          "text": "Reduce meal planning time",
          "type": "istar.Quality",
          "x": 350,
          "y": 67,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
          "text": "Enter preferences",
          "type": "istar.Task",
          "x": 200,
          "y": 242,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
          "text": "Select meals",
          "type": "istar.Task",
          "x": 452,
          "y": 243,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9",
          "text": "Shopping planning",
          "type": "istar.Goal",
          "x": 529,
          "y": 74,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
          "text": "Meal plan",
          "type": "istar.Goal",
          "x": 317,
          "y": 245,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
          "text": "Shopping list",
          "type": "istar.Goal",
          "x": 546,
          "y": 164,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "cc79be78-8d59-4f03-89bd-8a3492211e38",
          "text": "Register/Login",
          "type": "istar.Task",
          "x": 124,
          "y": 189,
          "customProperties": {
            "Description": ""
          }
        }
      ]
    },
    {
      "id": "403ec088-5914-4561-be3b-75a107ebbd43",
      "text": "Recipe catalog",
      "type": "istar.Actor",
      "x": 765,
      "y": 299,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "4b15838d-6207-4467-a119-00003587f69f",
          "text": "Provide recipe data",
          "type": "istar.Goal",
          "x": 835,
          "y": 346,
          "customProperties": {
            "Description": ""
          }
        }
      ]
    },
    {
      "id": "e1f67efe-4d00-4be4-8354-2d45f10962db",
      "text": "MealSwipe",
      "type": "istar.Agent",
      "x": 104,
      "y": 423,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "55bb22c4-983b-4148-9294-9bb9739c2361",
          "text": "Provide varying/healthy meal plan",
          "type": "istar.Quality",
          "x": 333,
          "y": 580,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "da960cc7-eeed-4f63-a524-74129589d1f8",
          "text": "Create a meal plan",
          "type": "istar.Task",
          "x": 300,
          "y": 499,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
          "text": "Create a shopping list",
          "type": "istar.Task",
          "x": 476,
          "y": 512,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "ea16fb0b-30c3-4a1d-9ec3-cd6b49cc0064",
          "text": "Respect dietary restrictions",
          "type": "istar.Quality",
          "x": 142,
          "y": 603,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "0a4bdd51-acf6-450e-a14a-0da81c85336c",
          "text": "Stay within budget",
          "type": "istar.Quality",
          "x": 492,
          "y": 593,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "7261ff5d-d688-4e18-8297-f16190d70a76",
          "text": "User accounts",
          "type": "istar.Goal",
          "x": 172,
          "y": 487,
          "customProperties": {
            "Description": ""
          }
        }
      ]
    }
  ],
  "orphans": [],
  "dependencies": [
    {
      "id": "69c1f743-f09f-42ef-823d-0226f921407b",
      "text": "Meal preferences",
      "type": "istar.Resource",
      "x": 222,
      "y": 360,
      "customProperties": {
        "Description": ""
      },
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "2eb6bfae-6953-48dd-90f2-37082f7d1abe"
    },
    {
      "id": "5899dce5-f234-4235-87e2-0b1da7d8a6a1",
      "text": "Selected meals",
      "type": "istar.Resource",
      "x": 454,
      "y": 351,
      "customProperties": {
        "Description": ""
      },
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "36c696e9-33d3-4ab3-b0f3-93dc535b756c"
    },
    {
      "id": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2",
      "text": "Provide meal plan",
      "type": "istar.Task",
      "x": 322,
      "y": 361,
      "customProperties": {
        "Description": ""
      },
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "e77a50c6-650b-4ee4-8610-353b86e2f6e1",
      "text": "Provide shopping list",
      "type": "istar.Task",
      "x": 559,
      "y": 353,
      "customProperties": {
        "Description": ""
      },
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "bd33fbc6-2df7-4911-a6fc-eca0bdc62ded",
      "text": "Ingredients/Preparation",
      "type": "istar.Resource",
      "x": 658,
      "y": 425,
      "customProperties": {
        "Description": ""
      },
      "source": "4b15838d-6207-4467-a119-00003587f69f",
      "target": "da960cc7-eeed-4f63-a524-74129589d1f8"
    },
    {
      "id": "dc2caff6-78c1-4cc6-9f8e-c5751a44f36c",
      "text": "Ingredient price data",
      "type": "istar.Resource",
      "x": 662,
      "y": 560,
      "customProperties": {
        "Description": ""
      },
      "source": "a641ea18-585c-477d-b750-47f9a6f18e1c",
      "target": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94"
    },
    {
      "id": "99538aa8-f97d-41b7-a6a6-3eeeacd3373c",
      "text": "User data",
      "type": "istar.Resource",
      "x": 122,
      "y": 340,
      "customProperties": {
        "Description": ""
      },
      "source": "7261ff5d-d688-4e18-8297-f16190d70a76",
      "target": "cc79be78-8d59-4f03-89bd-8a3492211e38"
    }
  ],
  "links": [
    {
      "id": "3f96fa7a-090e-4356-bc44-e7fe14c3664d",
      "type": "istar.DependencyLink",
      "source": "99538aa8-f97d-41b7-a6a6-3eeeacd3373c",
      "target": "cc79be78-8d59-4f03-89bd-8a3492211e38"
    },
    {
      "id": "5d308858-07a4-429a-a6fc-a79053a6eda3",
      "type": "istar.DependencyLink",
      "source": "7261ff5d-d688-4e18-8297-f16190d70a76",
      "target": "99538aa8-f97d-41b7-a6a6-3eeeacd3373c"
    },
    {
      "id": "f2c9683c-e020-4864-a6f6-f2ff4df960db",
      "type": "istar.DependencyLink",
      "source": "dc2caff6-78c1-4cc6-9f8e-c5751a44f36c",
      "target": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94"
    },
    {
      "id": "a9e6ed90-e0b7-435c-843d-af59e28b7933",
      "type": "istar.DependencyLink",
      "source": "a641ea18-585c-477d-b750-47f9a6f18e1c",
      "target": "dc2caff6-78c1-4cc6-9f8e-c5751a44f36c"
    },
    {
      "id": "84ce84b0-e72d-4e68-849d-a4527f56ec28",
      "type": "istar.DependencyLink",
      "source": "bd33fbc6-2df7-4911-a6fc-eca0bdc62ded",
      "target": "da960cc7-eeed-4f63-a524-74129589d1f8"
    },
    {
      "id": "52f6870b-1afc-4053-b4c0-6747c0651313",
      "type": "istar.DependencyLink",
      "source": "4b15838d-6207-4467-a119-00003587f69f",
      "target": "bd33fbc6-2df7-4911-a6fc-eca0bdc62ded"
    },
    {
      "id": "c77b2fe3-4de2-4182-a97a-949306a8a724",
      "type": "istar.DependencyLink",
      "source": "e77a50c6-650b-4ee4-8610-353b86e2f6e1",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "e2e670e7-9f5b-40f9-b33b-6d0b894b768b",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "e77a50c6-650b-4ee4-8610-353b86e2f6e1"
    },
    {
      "id": "b136dbd3-c0a6-4afb-b46e-eab1945bcb5f",
      "type": "istar.DependencyLink",
      "source": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "35d2c7fd-1b90-47c1-837e-3d4de589e7af",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2"
    },
    {
      "id": "c45ad96d-bab7-4f44-bede-7efc4e76eb7d",
      "type": "istar.DependencyLink",
      "source": "5899dce5-f234-4235-87e2-0b1da7d8a6a1",
      "target": "36c696e9-33d3-4ab3-b0f3-93dc535b756c"
    },
    {
      "id": "f9549857-36e0-45b1-a2da-fb3202989904",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "5899dce5-f234-4235-87e2-0b1da7d8a6a1"
    },
    {
      "id": "d86c77a6-53ca-4471-90ac-78017d1444ab",
      "type": "istar.DependencyLink",
      "source": "69c1f743-f09f-42ef-823d-0226f921407b",
      "target": "2eb6bfae-6953-48dd-90f2-37082f7d1abe"
    },
    {
      "id": "b14ee0d7-4be7-4f9f-ade7-c5c74bcb9d3e",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "69c1f743-f09f-42ef-823d-0226f921407b"
    },
    {
      "id": "40072a06-ae87-4928-82b9-d3f0fef0eed2",
      "type": "istar.ContributionLink",
      "source": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
      "target": "76f7ad3e-45fa-4156-9e34-269e7e07722d",
      "label": "help"
    },
    {
      "id": "1eddda0e-9449-41dc-8b87-a987ae76c09a",
      "type": "istar.ContributionLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "hurt"
    },
    {
      "id": "6b4d9bfc-66a1-4f48-ae03-93a91a908894",
      "type": "istar.AndRefinementLink",
      "source": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "db3a0f4b-8fde-4e0c-acb2-e840f1e2c155",
      "type": "istar.AndRefinementLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9"
    },
    {
      "id": "82e448e6-7393-4cff-91be-b7972d4c41ac",
      "type": "istar.ContributionLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "help"
    },
    {
      "id": "21af92fd-1fb3-467f-9251-459740a4261a",
      "type": "istar.AndRefinementLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "caf2e5a9-8b74-44da-8787-13bffa03924e",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "55bb22c4-983b-4148-9294-9bb9739c2361",
      "label": "make"
    },
    {
      "id": "952f35e5-40f4-4a54-90e7-620584ebd217",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "ea16fb0b-30c3-4a1d-9ec3-cd6b49cc0064",
      "label": "make"
    },
    {
      "id": "91bf057b-124b-493b-9432-706ab3a75250",
      "type": "istar.ContributionLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "0a4bdd51-acf6-450e-a14a-0da81c85336c",
      "label": "help"
    }
  ],
  "display": {
    "a641ea18-585c-477d-b750-47f9a6f18e1c": {
      "width": 98.51664733886719,
      "height": 50.399993896484375
    },
    "76f7ad3e-45fa-4156-9e34-269e7e07722d": {
      "width": 127.8385009765625,
      "height": 73.82441711425781
    },
    "db182597-f61e-4d1a-9d08-903ed35ee6ae": {
      "width": 107.83279418945312,
      "height": 71.32405090332031
    },
    "2eb6bfae-6953-48dd-90f2-37082f7d1abe": {
      "width": 106.79998779296875,
      "height": 53.81666564941406
    },
    "4fee5936-bc43-4b1b-9cc8-3341255e3fa9": {
      "width": 122.79998779296875,
      "height": 37.81666564941406
    },
    "4b15838d-6207-4467-a119-00003587f69f": {
      "width": 99.79998779296875,
      "height": 55.81666564941406
    },
    "55bb22c4-983b-4148-9294-9bb9739c2361": {
      "width": 133.84033203125,
      "height": 82.82533264160156
    },
    "ea16fb0b-30c3-4a1d-9ec3-cd6b49cc0064": {
      "width": 115,
      "height": 58
    },
    "0a4bdd51-acf6-450e-a14a-0da81c85336c": {
      "width": 115,
      "height": 58
    }
  },
  "tool": "pistar.2.1.0",
  "istar": "2.0",
  "saveDate": "Tue, 08 Dec 2026 15:49:12 GMT",
  "diagram": {
    "width": 1000,
    "height": 720,
    "customProperties": {
      "Description": ""
    }
  }
}
```