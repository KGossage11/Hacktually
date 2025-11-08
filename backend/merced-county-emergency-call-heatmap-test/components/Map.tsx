import React, { useEffect, useRef } from 'react';
import type { EmergencyCall } from '../types';
import { MERCED_COUNTY_CENTER } from '../constants';

// Declare L to tell TypeScript that it's available globally from the CDN script
declare const L: any;

interface MapComponentProps {
  data: EmergencyCall[];
}

export const MapComponent: React.FC<MapComponentProps> = ({ data }) => {
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapRef = useRef<any>(null);
  const heatLayerRef = useRef<any>(null);

  useEffect(() => {
    if (mapContainerRef.current && !mapRef.current) {
      // Initialize map only once
      const map = L.map(mapContainerRef.current).setView(MERCED_COUNTY_CENTER, 12);
      mapRef.current = map;

      // Add a dark tile layer
      L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
        subdomains: 'abcd',
        maxZoom: 20
      }).addTo(map);

      // Initialize heat layer
      // @ts-ignore - L.heatLayer is a plugin
      const heatLayer = L.heatLayer([], {
        radius: 25,
        blur: 15,
        maxZoom: 17,
        max: 1.0,
        gradient: {
          0.4: 'blue',
          0.6: 'yellow',
          0.8: 'orange',
          1.0: 'red'
        }
      }).addTo(map);
      heatLayerRef.current = heatLayer;
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    if (heatLayerRef.current) {
      const points = data.map(call => [call.lat, call.lng, call.intensity]);
      heatLayerRef.current.setLatLngs(points);
    }
  }, [data]);

  return <div ref={mapContainerRef} className="w-full h-full" />;
};