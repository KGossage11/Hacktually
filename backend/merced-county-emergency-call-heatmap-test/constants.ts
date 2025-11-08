
import { CallType, CallTypeInfo } from './types';

// Approximate center of Merced County, CA
export const MERCED_COUNTY_CENTER: [number, number] = [37.306969, -120.481972];
export const SIGMA_DEVIATION = 0.008;

// Bounding box for generating random points within Merced County
export const MERCED_COUNTY_BOUNDS = { // lat = y, lng = x
  // minLat: 37.25,
  minLat: MERCED_COUNTY_CENTER[0]-0.1,
  // maxLat: 37.35,
  maxLat: MERCED_COUNTY_CENTER[0]+0.075,
  // minLng: -120.6,
  minLng: MERCED_COUNTY_CENTER[1]-0.1,
  // maxLng: -120.3,
  maxLng: MERCED_COUNTY_CENTER[1]+0.1,
};

export const CALL_TYPES_INFO: CallTypeInfo[] = [
  // { type: CallType.MEDICAL, label: 'Medical', color: 'bg-blue-500' },
  // { type: CallType.FIRE, label: 'Fire', color: 'bg-red-500' },
  // { type: CallType.POLICE, label: 'Police', color: 'bg-yellow-500' },
  // { type: CallType.TRAFFIC, label: 'Traffic', color: 'bg-green-500' },
  { type: CallType.LOW, label: 'Low', color: 'bg-yellow-500' },
  { type: CallType.HIGH, label: 'High', color: 'bg-red-500' },
];

export interface Hotspot {
    name: string;
    lat: number;
    lng: number;
    weight: number; // Probability weight (0.0 to 1.0)
    highPriorityBias: number; // Probability of generating a High Priority call here
}

export const HOTSPOTS = [
    {
        name: "Downtown West",
        lat: 37.3086, 
        lng: -120.4923,
        weight: 0.18, // 30% of calls generated here
        highPriorityBias: 0.30 // 30% of calls here are High Priority
    },
    {
        name: "Downtown East",
        lat: 37.3025, 
        lng: -120.4655,
        weight: 0.18, // 18% of calls generated here
        highPriorityBias: 0.30 // 30% of calls here are High Priority
    },
    {
        name: "Central Merced",
        lat: 37.3202,
        lng: -120.4748,
        weight: 0.14, // 10% of calls generated here
        highPriorityBias: 0.30 // 30% of calls here are High Priority
    },
    {
        name: "North Neighborhood",
        lat: 37.3512, 
        lng: -120.4769,
        weight: 0.1, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "West Neighborhood",
        lat: 37.3339, 
        lng: -120.4897,
        weight: 0.1, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "East Neighborhood",
        lat: 37.3225, 
        lng: -120.4551,
        weight: 0.10, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "Southwest Neighborhood",
        lat: 37.2947, 
        lng: -120.4981,
        weight: 0.08, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "Southeast Neighborhood",
        lat: 37.2863, 
        lng: -120.4428,
        weight: 0.1, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "Way north",
        lat: 37.3725, 
        lng: -120.4549,
        weight: 0.02, // 2% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
];

export const HOTSPOTS_NIGHT = [
    {
        name: "Downtown West",
        lat: 37.3086, 
        lng: -120.4923,
        weight: 0.05, // 30% of calls generated here
        highPriorityBias: 0.30 // 30% of calls here are High Priority
    },
    {
        name: "Downtown East",
        lat: 37.3025, 
        lng: -120.4655,
        weight: 0.05, // 18% of calls generated here
        highPriorityBias: 0.30 // 30% of calls here are High Priority
    },
    {
        name: "Central Merced",
        lat: 37.3202,
        lng: -120.4748,
        weight: 0.10, // 10% of calls generated here
        highPriorityBias: 0.30 // 30% of calls here are High Priority
    },
    {
        name: "North Neighborhood",
        lat: 37.3512, 
        lng: -120.4769,
        weight: 0.17, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "West Neighborhood",
        lat: 37.3339, 
        lng: -120.4897,
        weight: 0.16, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "East Neighborhood",
        lat: 37.3225, 
        lng: -120.4551,
        weight: 0.17, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "Southwest Neighborhood",
        lat: 37.2947, 
        lng: -120.4981,
        weight: 0.12, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "Southeast Neighborhood",
        lat: 37.2863, 
        lng: -120.4428,
        weight: 0.14, // 5% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
    {
        name: "Way north",
        lat: 37.3725, 
        lng: -120.4549,
        weight: 0.04, // 2% of calls generated here
        highPriorityBias: 0.50 // 50% of calls here are High Priority
    },
];