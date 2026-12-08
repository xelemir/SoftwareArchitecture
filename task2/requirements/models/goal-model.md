# Goal model
## Goal model graphic
![goal model for MealSwipe](goalModel.svg)

## List of goals (incl. IDs)
- G-XX: Goal
- SG-XX: Softgoal/Quality goal
- GT-XX: (Goal) Task

|ID|Goal|
|--|--|
|G-01|Meal plan|
|G-02|Shopping list|
|G-03|Shopping planning|
|G-04|Sell promoted items|
|G-05|User account|
|QG-01|Easy/enjoyable meal selection|
|QG-02|Provide varying/healthy meal plan|
|QG-03|Reduce meal planning time|
|QG-04|Reduce shopping costs|
|T-01|Enter preferences|
|T-02|Create a meal plan|
|T-03|Select meals|
|T-04|Create a shopping list|
|T-05|Register/Login|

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
      "id": "e1f67efe-4d00-4be4-8354-2d45f10962db",
      "text": "MealSwipe",
      "type": "istar.Agent",
      "x": 86,
      "y": 418,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "55bb22c4-983b-4148-9294-9bb9739c2361",
          "text": "Provide varying/healty meal plan",
          "type": "istar.Quality",
          "x": 315,
          "y": 575,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "da960cc7-eeed-4f63-a524-74129589d1f8",
          "text": "Create a meal plan",
          "type": "istar.Task",
          "x": 316,
          "y": 485,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
          "text": "Create a shopping list",
          "type": "istar.Task",
          "x": 458,
          "y": 507,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "8ab868fe-4412-4916-bd79-6782d263e9b0",
          "text": "User accounts",
          "type": "istar.Goal",
          "x": 171,
          "y": 477,
          "customProperties": {
            "Description": ""
          }
        }
      ]
    },
    {
      "id": "403ec088-5914-4561-be3b-75a107ebbd43",
      "text": "Supermarket",
      "type": "istar.Actor",
      "x": 761,
      "y": 49,
      "customProperties": {
        "Description": ""
      },
      "nodes": [
        {
          "id": "4b15838d-6207-4467-a119-00003587f69f",
          "text": "Sell promoted items",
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
          "x": 175,
          "y": 57,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
          "text": "Reduce meal planning time",
          "type": "istar.Quality",
          "x": 307,
          "y": 68,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
          "text": "Enter preferences",
          "type": "istar.Task",
          "x": 225,
          "y": 254,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
          "text": "Select meals",
          "type": "istar.Task",
          "x": 471,
          "y": 241,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9",
          "text": "Shopping planning",
          "type": "istar.Goal",
          "x": 577,
          "y": 111,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
          "text": "Meal plan",
          "type": "istar.Goal",
          "x": 344,
          "y": 244,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
          "text": "Shopping list",
          "type": "istar.Goal",
          "x": 546,
          "y": 172,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "7a7bc964-d7f6-4f75-98a2-ec29f9691293",
          "text": "Register/Login",
          "type": "istar.Task",
          "x": 128,
          "y": 210,
          "customProperties": {
            "Description": ""
          }
        },
        {
          "id": "d9f1cbf1-fe85-4dfe-9dbd-978d070ab5b1",
          "text": "Reduce shopping cost",
          "type": "istar.Quality",
          "x": 431,
          "y": 52,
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
      "x": 248,
      "y": 351,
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
      "x": 345,
      "y": 352,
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
      "id": "7815625c-b99e-4271-976a-ca9fa7fd14d7",
      "text": "User data",
      "type": "istar.Resource",
      "x": 140,
      "y": 350,
      "customProperties": {
        "Description": ""
      },
      "source": "7a7bc964-d7f6-4f75-98a2-ec29f9691293",
      "target": "8ab868fe-4412-4916-bd79-6782d263e9b0"
    }
  ],
  "links": [
    {
      "id": "2621d2d8-670c-4cec-9936-25e44a821175",
      "type": "istar.DependencyLink",
      "source": "7815625c-b99e-4271-976a-ca9fa7fd14d7",
      "target": "8ab868fe-4412-4916-bd79-6782d263e9b0"
    },
    {
      "id": "719e4e3d-b592-47c0-ac71-23a817e77c1d",
      "type": "istar.DependencyLink",
      "source": "7a7bc964-d7f6-4f75-98a2-ec29f9691293",
      "target": "7815625c-b99e-4271-976a-ca9fa7fd14d7"
    },
    {
      "id": "86c017fe-fed1-4f6e-bef2-a38621891b51",
      "type": "istar.DependencyLink",
      "source": "e77a50c6-650b-4ee4-8610-353b86e2f6e1",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "21a5828f-e276-41bd-b53f-6f90bf1b88b6",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "e77a50c6-650b-4ee4-8610-353b86e2f6e1"
    },
    {
      "id": "974f60b8-f11c-4341-8b9b-eb639581d388",
      "type": "istar.DependencyLink",
      "source": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "ed7c4c44-e59a-4fa0-b77d-54f42e467c00",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2"
    },
    {
      "id": "52600cb6-c8e5-4c3b-b302-7a2f30bc1fe2",
      "type": "istar.DependencyLink",
      "source": "5899dce5-f234-4235-87e2-0b1da7d8a6a1",
      "target": "36c696e9-33d3-4ab3-b0f3-93dc535b756c"
    },
    {
      "id": "29df7594-bfcd-4aa7-8f5a-5f8ef22a2c07",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "5899dce5-f234-4235-87e2-0b1da7d8a6a1"
    },
    {
      "id": "439f3c1f-7b22-4576-a24e-e4c4fa807276",
      "type": "istar.DependencyLink",
      "source": "69c1f743-f09f-42ef-823d-0226f921407b",
      "target": "2eb6bfae-6953-48dd-90f2-37082f7d1abe"
    },
    {
      "id": "1daa4555-a1f4-43a9-bbf9-45238c90a392",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "69c1f743-f09f-42ef-823d-0226f921407b"
    },
    {
      "id": "59b0ff31-96ed-4313-b21b-d573a571fb8c",
      "type": "istar.DependencyLink",
      "source": "0f49ee7e-031b-49bc-9668-2c23b6fba7d5",
      "target": "4b15838d-6207-4467-a119-00003587f69f"
    },
    {
      "id": "9bc6d394-ce20-4003-8fab-24cfcf789113",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "0f49ee7e-031b-49bc-9668-2c23b6fba7d5"
    },
    {
      "id": "26c1de6b-f3dc-46bb-9e64-f3e33389737c",
      "type": "istar.ContributionLink",
      "source": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
      "target": "76f7ad3e-45fa-4156-9e34-269e7e07722d",
      "label": "help"
    },
    {
      "id": "69abae3b-cf89-434b-8772-6c7d14e40258",
      "type": "istar.ContributionLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "hurt"
    },
    {
      "id": "465f0a62-0b48-4fdb-98fd-5ba1c1c732a7",
      "type": "istar.AndRefinementLink",
      "source": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "2b1b26bc-04f1-466e-9d1f-acc3926d63f8",
      "type": "istar.AndRefinementLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9"
    },
    {
      "id": "01bdc68f-4ae0-42a5-a5d9-cb7d3273c301",
      "type": "istar.ContributionLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "help"
    },
    {
      "id": "be05ebc5-e1bc-40e4-a6c1-4e61b0bd7fda",
      "type": "istar.AndRefinementLink",
      "source": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
      "target": "36c696e9-33d3-4ab3-b0f3-93dc535b756c"
    },
    {
      "id": "2b92a600-cf3c-478b-9321-c80be9200db7",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "55bb22c4-983b-4148-9294-9bb9739c2361",
      "label": "make"
    },
    {
      "id": "6aef13cc-338a-4285-8bb6-18e170c5a40a",
      "type": "istar.ContributionLink",
      "source": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9",
      "target": "d9f1cbf1-fe85-4dfe-9dbd-978d070ab5b1",
      "label": "help"
    }
  ],
  "display": {
    "55bb22c4-983b-4148-9294-9bb9739c2361": {
      "width": 133.84033203125,
      "height": 82.82533264160156
    },
    "4b15838d-6207-4467-a119-00003587f69f": {
      "width": 99.79998779296875,
      "height": 55.81666564941406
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
    "d9f1cbf1-fe85-4dfe-9dbd-978d070ab5b1": {
      "width": 100.91433715820312,
      "height": 68.82378768920898
    }
  },
  "tool": "pistar.2.1.0",
  "istar": "2.0",
  "saveDate": "Tue, 08 Dec 2026 14:34:49 GMT",
  "diagram": {
    "width": 1000,
    "height": 700,
    "customProperties": {
      "Description": ""
    }
  }
}
```