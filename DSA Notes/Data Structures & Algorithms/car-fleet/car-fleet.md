<!-- dsa-vault 103800ef8020ee56a1a7ec7c866e729947c2642226b82a58d19b1afafc3721d2 -->
# Car Fleet

[Course home](../../Start%20Here.md) · [Data Structures & Algorithms](../_Index.md)

Repository folder: `Data Structures & Algorithms/car-fleet`

## Submissions

### submission-1.cpp

```cpp
class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        vector<pair<int,double>> cars;
        for(int i=0;i<position.size();i++)
        {
            double time=(double)(target-position[i])/speed[i];
            cars.push_back({position[i],time});
        }

        sort(cars.begin(),cars.end());

        int fleet = 0;

        double fleettime=0;

        for(int i=cars.size()-1;i>=0;i--)
        {
            double currenttime=cars[i].second;
            if(currenttime>fleettime)
            {
                fleet++;
                fleettime=currenttime;
            }
        }

        return fleet ;
    }
};
```

### submission-2.cpp

```cpp
class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        vector<pair<int,double>> cars;
        for(int i=0;i<position.size();i++)
        {
            double time=(double)(target-position[i])/speed[i];
            cars.push_back({position[i],time});
        }

        sort(cars.begin(),cars.end());

        int fleet = 0;

        double fleettime=0;

        for(int i=cars.size()-1;i>=0;i--)
        {
            double currenttime=cars[i].second;
            if(currenttime>fleettime)
            {
                fleet++;
                fleettime=currenttime;
            }
        }

        return fleet ;
    }
};
```

### submission-3.cpp

```cpp
class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        vector<pair<int,double>> cars;
        for(int i=0;i<position.size();i++)
        {
            double time=(double)(target-position[i])/speed[i];
            cars.push_back({position[i],time});
        }

        sort(cars.begin(),cars.end());

        int fleet = 0;

        double fleettime=0;

        for(int i=cars.size()-1;i>=0;i--)
        {
            double currenttime=cars[i].second;
            if(currenttime>fleettime)
            {
                fleet++;
                fleettime=currenttime;
            }
        }

        return fleet ;
    }
};
```
