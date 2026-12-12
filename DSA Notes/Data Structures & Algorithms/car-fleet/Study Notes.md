# Car Fleet

## Question

Count the groups arriving at the target when cars cannot pass each other.

[Original question](https://neetcode.io/problems/car-fleet/question)

## Solution

Sort by starting position and scan nearest to farthest. A car whose free travel time is at most the current fleet time catches that fleet; a greater time starts a new fleet. Equality includes meeting at the destination.

## Complexity

O(n log n) time, O(n) auxiliary space.

## Submitted code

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

## My notes
