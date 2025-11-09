import { CallType, CallTypeInfo, Hotspot } from './types';

// Approximate center of Merced County, CA
export const MERCED_COUNTY_CENTER: [number, number] = [37.306969, -120.481972];
export const SIGMA_DEVIATION = 0.008;

// Bounding box for generating random points within Merced County
export const MERCED_COUNTY_BOUNDS = {
  minLat: MERCED_COUNTY_CENTER[0] - 0.1,
  maxLat: MERCED_COUNTY_CENTER[0] + 0.075,
  minLng: MERCED_COUNTY_CENTER[1] - 0.1,
  maxLng: MERCED_COUNTY_CENTER[1] + 0.1,
};

export const CALL_TYPES_INFO: CallTypeInfo[] = [
  { type: CallType.LOW, label: 'Low', color: 'bg-yellow-500' },
  { type: CallType.HIGH, label: 'High', color: 'bg-red-500' },
];

// Daytime hotspots (5am - 7pm)
export const HOTSPOTS: Hotspot[] = [
  {
    name: "Downtown West",
    lat: 37.3086, 
    lng: -120.4923,
    weight: 0.18,
    highPriorityBias: 0.30
  },
  {
    name: "Downtown East",
    lat: 37.3025, 
    lng: -120.4655,
    weight: 0.18,
    highPriorityBias: 0.30
  },
  {
    name: "Central Merced",
    lat: 37.3202,
    lng: -120.4748,
    weight: 0.14,
    highPriorityBias: 0.30
  },
  {
    name: "North Neighborhood",
    lat: 37.3512, 
    lng: -120.4769,
    weight: 0.1,
    highPriorityBias: 0.50
  },
  {
    name: "West Neighborhood",
    lat: 37.3339, 
    lng: -120.4897,
    weight: 0.1,
    highPriorityBias: 0.50
  },
  {
    name: "East Neighborhood",
    lat: 37.3225, 
    lng: -120.4551,
    weight: 0.10,
    highPriorityBias: 0.50
  },
  {
    name: "Southwest Neighborhood",
    lat: 37.2947, 
    lng: -120.4981,
    weight: 0.08,
    highPriorityBias: 0.50
  },
  {
    name: "Southeast Neighborhood",
    lat: 37.2863, 
    lng: -120.4428,
    weight: 0.1,
    highPriorityBias: 0.50
  },
  {
    name: "Way north",
    lat: 37.3725, 
    lng: -120.4549,
    weight: 0.02,
    highPriorityBias: 0.50
  },
];

// Nighttime hotspots (7pm - 5am)
export const HOTSPOTS_NIGHT: Hotspot[] = [
  {
    name: "Downtown West",
    lat: 37.3086, 
    lng: -120.4923,
    weight: 0.05,
    highPriorityBias: 0.30
  },
  {
    name: "Downtown East",
    lat: 37.3025, 
    lng: -120.4655,
    weight: 0.05,
    highPriorityBias: 0.30
  },
  {
    name: "Central Merced",
    lat: 37.3202,
    lng: -120.4748,
    weight: 0.10,
    highPriorityBias: 0.30
  },
  {
    name: "North Neighborhood",
    lat: 37.3512, 
    lng: -120.4769,
    weight: 0.17,
    highPriorityBias: 0.50
  },
  {
    name: "West Neighborhood",
    lat: 37.3339, 
    lng: -120.4897,
    weight: 0.16,
    highPriorityBias: 0.50
  },
  {
    name: "East Neighborhood",
    lat: 37.3225, 
    lng: -120.4551,
    weight: 0.17,
    highPriorityBias: 0.50
  },
  {
    name: "Southwest Neighborhood",
    lat: 37.2947, 
    lng: -120.4981,
    weight: 0.12,
    highPriorityBias: 0.50
  },
  {
    name: "Southeast Neighborhood",
    lat: 37.2863, 
    lng: -120.4428,
    weight: 0.14,
    highPriorityBias: 0.50
  },
  {
    name: "Way north",
    lat: 37.3725, 
    lng: -120.4549,
    weight: 0.04,
    highPriorityBias: 0.50
  },
];