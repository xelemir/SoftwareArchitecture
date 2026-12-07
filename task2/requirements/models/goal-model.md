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
|G-04|Share recipe data|Recipe catalog|
|QG-01|Easy/enjoyable meal selection|User|
|QG-02|Provide varying/healthy meal plan|MealSwipe|
|QG-03|Reduce meal planning time|User|
|QG-04|Respect dietary restrictions|MealSwipe|
|QG-05|Stay within budget|MealSwipe|
|T-01|Enter preferences|User|
|T-02|Create a meal plan|MealSwipe|
|T-03|Select meals|User|
|T-04|Create a shopping list|MealSwipe|

T-03 *Select meals*: the user selects meals by liking recipes during discovery. MealSwipe generates the meal plan from the liked recipes (T-02). Prices come from the recipe catalog, not from a live supermarket interface (live prices are out of scope).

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
          "x": 343,
          "y": 57,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
          "text": "Enter preferences",
          "type": "istar.Task",
          "x": 178,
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
          "x": 537,
          "y": 77,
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
        }
      ]
    },
    {
      "id": "403ec088-5914-4561-be3b-75a107ebbd43",
      "text": "Recipe catalog",
      "type": "istar.Actor",
      "x": 761,
      "y": 49,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "4b15838d-6207-4467-a119-00003587f69f",
          "text": "Share recipe data",
          "type": "istar.Goal",
          "x": 839,
          "y": 108,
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
      "x": 112,
      "y": 420,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "55bb22c4-983b-4148-9294-9bb9739c2361",
          "text": "Provide varying/healthy meal plan",
          "type": "istar.Quality",
          "x": 341,
          "y": 577,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "da960cc7-eeed-4f63-a524-74129589d1f8",
          "text": "Create a meal plan",
          "type": "istar.Task",
          "x": 211,
          "y": 523,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
          "text": "Create a shopping list",
          "type": "istar.Task",
          "x": 484,
          "y": 509,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "ea16fb0b-30c3-4a1d-9ec3-cd6b49cc0064",
          "text": "Respect dietary restrictions",
          "type": "istar.Quality",
          "x": 150,
          "y": 600,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "0a4bdd51-acf6-450e-a14a-0da81c85336c",
          "text": "Stay within budget",
          "type": "istar.Quality",
          "x": 500,
          "y": 590,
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
      "id": "0f49ee7e-031b-49bc-9668-2c23b6fba7d5",
      "text": "Item prices",
      "type": "istar.Resource",
      "x": 782,
      "y": 326,
      "customProperties": {
        "Description": ""
      },
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "4b15838d-6207-4467-a119-00003587f69f"
    },
    {
      "id": "69c1f743-f09f-42ef-823d-0226f921407b",
      "text": "Meal preferences",
      "type": "istar.Resource",
      "x": 209,
      "y": 365,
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
    }
  ],
  "links": [
    {
      "id": "789b4757-0d0d-4ce9-9422-eee7275ee97b",
      "type": "istar.DependencyLink",
      "source": "e77a50c6-650b-4ee4-8610-353b86e2f6e1",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "fbaaf9ec-589e-457f-8251-f119f29e4750",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "e77a50c6-650b-4ee4-8610-353b86e2f6e1"
    },
    {
      "id": "be2a13c0-31de-443e-92cc-8f36b1e1dc36",
      "type": "istar.DependencyLink",
      "source": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "fd6a5582-9e37-46c2-a3bb-bc83fb446d95",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2"
    },
    {
      "id": "ba664ae5-2c51-4d81-aa0a-7122741597bc",
      "type": "istar.DependencyLink",
      "source": "5899dce5-f234-4235-87e2-0b1da7d8a6a1",
      "target": "36c696e9-33d3-4ab3-b0f3-93dc535b756c"
    },
    {
      "id": "ff93a498-dbd3-4961-b8ad-b6d56419e361",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "5899dce5-f234-4235-87e2-0b1da7d8a6a1"
    },
    {
      "id": "d610c0bd-aeae-4c8c-bd5a-e713c3d98981",
      "type": "istar.DependencyLink",
      "source": "69c1f743-f09f-42ef-823d-0226f921407b",
      "target": "2eb6bfae-6953-48dd-90f2-37082f7d1abe"
    },
    {
      "id": "025339f5-6f9f-4184-8dcc-281187f99838",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "69c1f743-f09f-42ef-823d-0226f921407b"
    },
    {
      "id": "584e1b44-01ce-4027-9ce0-efcc72e3a106",
      "type": "istar.DependencyLink",
      "source": "0f49ee7e-031b-49bc-9668-2c23b6fba7d5",
      "target": "4b15838d-6207-4467-a119-00003587f69f"
    },
    {
      "id": "79681940-2b46-4a01-a361-be9b67e4b20d",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "0f49ee7e-031b-49bc-9668-2c23b6fba7d5"
    },
    {
      "id": "9b29aa25-06d7-47ad-8bb6-7bfb7d32c7b9",
      "type": "istar.ContributionLink",
      "source": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
      "target": "76f7ad3e-45fa-4156-9e34-269e7e07722d",
      "label": "help"
    },
    {
      "id": "857a7139-d55d-4a19-86f0-e656a68df865",
      "type": "istar.ContributionLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "hurt"
    },
    {
      "id": "efee5d38-7f28-4522-a9e3-5ee5987efad9",
      "type": "istar.AndRefinementLink",
      "source": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "13c2dd9a-eedd-4551-b8de-cb59ae75a479",
      "type": "istar.AndRefinementLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9"
    },
    {
      "id": "e49810d6-ae4c-433b-ae89-ddc7de31574b",
      "type": "istar.ContributionLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "help"
    },
    {
      "id": "536b8f98-4889-45c5-a30f-47ca3c4a3f72",
      "type": "istar.AndRefinementLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "f8326134-4141-404d-aea5-6235ab7f84f1",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "55bb22c4-983b-4148-9294-9bb9739c2361",
      "label": "make"
    },
    {
      "id": "be6faca7-698a-42c7-984e-3d4de4e96015",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "ea16fb0b-30c3-4a1d-9ec3-cd6b49cc0064",
      "label": "make"
    },
    {
      "id": "56629588-941d-4c94-95d0-ff9caa9a5236",
      "type": "istar.ContributionLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "0a4bdd51-acf6-450e-a14a-0da81c85336c",
      "label": "help"
    }
  ],
  "display": {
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
  "saveDate": "Thu, 03 Dec 2026 17:41:49 GMT",
  "diagram": {
    "width": 1000,
    "height": 720,
    "customProperties": {
      "Description": ""
    }
  }
}
```