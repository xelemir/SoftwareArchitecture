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
|G-05|User accounts|MealSwipe|
|QG-01|Easy/enjoyable meal selection|User|
|QG-02|Provide varying/healthy meal plan|MealSwipe|
|QG-03|Reduce meal planning time|User|
|QG-04|Respect dietary restrictions|MealSwipe|
|QG-05|Stay within budget|MealSwipe|
|T-01|Enter preferences|User|
|T-02|Create a meal plan|MealSwipe|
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
```json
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
          "x": 477,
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
    },
    {
      "id": "f795ac5d-ab4e-4d78-b319-276d4a109555",
      "text": "Ingredients/Preparation",
      "type": "istar.Resource",
      "x": 649,
      "y": 427,
      "customProperties": {
        "Description": ""
      },
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "4b15838d-6207-4467-a119-00003587f69f"
    }
  ],
  "links": [
    {
      "id": "63b41b78-8637-4093-bf37-3068c1cb5c82",
      "type": "istar.DependencyLink",
      "source": "f795ac5d-ab4e-4d78-b319-276d4a109555",
      "target": "4b15838d-6207-4467-a119-00003587f69f"
    },
    {
      "id": "4b0e1401-0746-4ac2-ae4d-02a54a2c4e41",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "f795ac5d-ab4e-4d78-b319-276d4a109555"
    },
    {
      "id": "a0f290b5-b640-4daf-8209-b77de1df986d",
      "type": "istar.DependencyLink",
      "source": "99538aa8-f97d-41b7-a6a6-3eeeacd3373c",
      "target": "cc79be78-8d59-4f03-89bd-8a3492211e38"
    },
    {
      "id": "6c9f2626-1979-4c6a-9786-a416340b58bd",
      "type": "istar.DependencyLink",
      "source": "7261ff5d-d688-4e18-8297-f16190d70a76",
      "target": "99538aa8-f97d-41b7-a6a6-3eeeacd3373c"
    },
    {
      "id": "faa686b4-563c-4f05-a686-39e88ea2f2ac",
      "type": "istar.DependencyLink",
      "source": "e77a50c6-650b-4ee4-8610-353b86e2f6e1",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "adefc7b4-ac2a-4124-8b3f-68326da3e99a",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "e77a50c6-650b-4ee4-8610-353b86e2f6e1"
    },
    {
      "id": "5cf3ef8a-80b7-45c8-a8c8-382b337f3a7a",
      "type": "istar.DependencyLink",
      "source": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "45be384f-bc41-44c9-959d-c1a6b6ff177f",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "e13e8df9-3547-4ca4-b0da-f2ad1b5de5c2"
    },
    {
      "id": "5abedbb5-7b3e-4654-878f-e4c4f6c924c0",
      "type": "istar.DependencyLink",
      "source": "5899dce5-f234-4235-87e2-0b1da7d8a6a1",
      "target": "36c696e9-33d3-4ab3-b0f3-93dc535b756c"
    },
    {
      "id": "fe6e4600-8fdc-4a3c-80b7-af751f764a61",
      "type": "istar.DependencyLink",
      "source": "14c93f7b-2a1c-420a-8c96-7b15c6b2fe94",
      "target": "5899dce5-f234-4235-87e2-0b1da7d8a6a1"
    },
    {
      "id": "a3a68a47-e63f-42ed-9f45-6a6323555e5e",
      "type": "istar.DependencyLink",
      "source": "69c1f743-f09f-42ef-823d-0226f921407b",
      "target": "2eb6bfae-6953-48dd-90f2-37082f7d1abe"
    },
    {
      "id": "2af8abf0-bad8-4931-be9a-3f4787e89597",
      "type": "istar.DependencyLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "69c1f743-f09f-42ef-823d-0226f921407b"
    },
    {
      "id": "9dbb61f2-ced7-400b-9846-b3bb7fed2a07",
      "type": "istar.ContributionLink",
      "source": "2eb6bfae-6953-48dd-90f2-37082f7d1abe",
      "target": "76f7ad3e-45fa-4156-9e34-269e7e07722d",
      "label": "help"
    },
    {
      "id": "fbf363e8-8e11-4557-86a2-194ee62167f6",
      "type": "istar.ContributionLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "hurt"
    },
    {
      "id": "cb4cf4fd-7b0c-4a5e-8c4e-2af31c92cf8d",
      "type": "istar.AndRefinementLink",
      "source": "19cc8e73-8ddc-4873-8549-bb7e28721bea",
      "target": "c6bf8947-8136-4520-94dc-db1f9fc00cfa"
    },
    {
      "id": "e7c3709a-23f5-4810-bb65-833b945c4f7d",
      "type": "istar.AndRefinementLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "4fee5936-bc43-4b1b-9cc8-3341255e3fa9"
    },
    {
      "id": "639341f1-f0f5-449e-b343-4548086160b4",
      "type": "istar.ContributionLink",
      "source": "c6bf8947-8136-4520-94dc-db1f9fc00cfa",
      "target": "db182597-f61e-4d1a-9d08-903ed35ee6ae",
      "label": "help"
    },
    {
      "id": "f470a2f4-b4d4-4f87-84cc-16077859334a",
      "type": "istar.AndRefinementLink",
      "source": "36c696e9-33d3-4ab3-b0f3-93dc535b756c",
      "target": "19cc8e73-8ddc-4873-8549-bb7e28721bea"
    },
    {
      "id": "8a7126da-a366-4b0c-b03c-5fd518291991",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "55bb22c4-983b-4148-9294-9bb9739c2361",
      "label": "make"
    },
    {
      "id": "09e0fd8f-2110-448f-a316-2324c9b37d27",
      "type": "istar.ContributionLink",
      "source": "da960cc7-eeed-4f63-a524-74129589d1f8",
      "target": "ea16fb0b-30c3-4a1d-9ec3-cd6b49cc0064",
      "label": "make"
    },
    {
      "id": "d66d5c2c-e7ec-46bd-819b-0e4abc8fb144",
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
  "saveDate": "Wed, 09 Dec 2026 12:19:08 GMT",
  "diagram": {
    "width": 1000,
    "height": 720,
    "customProperties": {
      "Description": ""
    }
  }
}
```