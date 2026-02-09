import {
  SiAngular,
  SiApache,
  SiBootstrap,
  SiContentful,
  SiDjango,
  SiDotnet,
  SiDrupal,
  SiExpress,
  SiFirebase,
  SiFlask,
  SiGhost,
  SiHtml5,
  SiJoomla,
  SiMongodb,
  SiMysql,
  SiNestjs,
  SiNextdotjs,
  SiNodedotjs,
  SiPostgresql,
  SiPrismic,
  SiReact,
  SiRedis,
  SiSanity,
  SiSass,
  SiShopify,
  SiSpring,
  SiSquarespace,
  SiStrapi,
  SiSupabase,
  SiSvelte,
  SiTailwindcss,
  SiVuedotjs,
  SiWebflow,
  SiWix,
  SiWoocommerce,
  SiWordpress,
} from "@icons-pack/react-simple-icons";
import { Database, Globe, Network, Package, Shield, Wifi } from "lucide-react";

export const getServiceIcon = (protocol: string) => {
  switch (protocol.toLowerCase()) {
    case "http":
    case "https":
      return Globe;
    case "ssh":
      return Shield;
    case "mysql":
    case "postgresql":
      return Database;
    case "dns":
      return Wifi;
    default:
      return Network;
  }
};

export const getServiceColor = (protocol: string) => {
  switch (protocol.toLowerCase()) {
    case "http":
      return "bg-blue-100 text-blue-700";
    case "https":
      return "bg-green-100 text-green-700";
    case "ssh":
      return "bg-purple-100 text-purple-700";
    case "ftp":
      return "bg-orange-100 text-orange-700";
    case "mysql":
    case "postgresql":
      return "bg-indigo-100 text-indigo-700";
    case "dns":
      return "bg-cyan-100 text-cyan-700";
    case "rdp":
      return "bg-red-100 text-red-700";
    default:
      return "bg-gray-100 text-gray-700";
  }
};

export const getTechIcon = (tech: string) => {
  const techLower = tech.toLowerCase().trim();

  // Buscar coincidencias parciales (funciona también para coincidencias exactas)
  const iconMap = {
    apache: SiApache,
    html: SiHtml5,
    sass: SiSass,
    scss: SiSass,
    tailwind: SiTailwindcss,
    bootstrap: SiBootstrap,
    react: SiReact,
    vue: SiVuedotjs,
    angular: SiAngular,
    svelte: SiSvelte,
    next: SiNextdotjs,
    node: SiNodedotjs,
    express: SiExpress,
    nest: SiNestjs,
    django: SiDjango,
    flask: SiFlask,
    spring: SiSpring,
    ".net": SiDotnet,
    dotnet: SiDotnet,
    mongo: SiMongodb,
    postgres: SiPostgresql,
    mysql: SiMysql,
    redis: SiRedis,
    firebase: SiFirebase,
    supabase: SiSupabase,
    wordpress: SiWordpress,
    wix: SiWix,
    shopify: SiShopify,
    webflow: SiWebflow,
    squarespace: SiSquarespace,
    joomla: SiJoomla,
    drupal: SiDrupal,
    ghost: SiGhost,
    strapi: SiStrapi,
    contentful: SiContentful,
    sanity: SiSanity,
    prismic: SiPrismic,
    woocommerce: SiWoocommerce,
  };

  // Buscar si el string contiene alguna de las palabras clave
  for (const [key, icon] of Object.entries(iconMap)) {
    if (techLower.includes(key)) {
      return icon;
    }
  }

  return Package;
};

export const getTechColor = (tech: string) => {
  const techLower = tech.toLowerCase().trim();

  const colorMap = {
    apache: "bg-orange-100 text-orange-700",
    html: "bg-orange-100 text-orange-700",
    sass: "bg-pink-100 text-pink-700",
    scss: "bg-pink-100 text-pink-700",
    tailwind: "bg-cyan-100 text-cyan-700",
    bootstrap: "bg-purple-100 text-purple-700",
    react: "bg-cyan-100 text-cyan-800",
    vue: "bg-green-100 text-green-800",
    angular: "bg-red-100 text-red-800",
    svelte: "bg-orange-100 text-orange-800",
    next: "bg-gray-200 text-gray-900",
    node: "bg-green-100 text-green-800",
    express: "bg-gray-200 text-gray-900",
    nest: "bg-red-100 text-red-700",
    django: "bg-green-200 text-green-900",
    flask: "bg-gray-200 text-gray-900",
    spring: "bg-green-100 text-green-800",
    ".net": "bg-purple-100 text-purple-800",
    dotnet: "bg-purple-100 text-purple-800",
    mongo: "bg-green-100 text-green-800",
    postgres: "bg-indigo-100 text-indigo-700",
    mysql: "bg-blue-100 text-blue-800",
    redis: "bg-red-100 text-red-800",
    firebase: "bg-yellow-100 text-yellow-800",
    supabase: "bg-emerald-100 text-emerald-800",
    wordpress: "bg-blue-100 text-blue-800",
    wix: "bg-blue-100 text-blue-800",
    shopify: "bg-green-100 text-green-800",
    webflow: "bg-blue-100 text-blue-800",
    squarespace: "bg-gray-200 text-gray-900",
    joomla: "bg-blue-100 text-blue-800",
    drupal: "bg-blue-100 text-blue-800",
    ghost: "bg-gray-200 text-gray-900",
    strapi: "bg-purple-100 text-purple-800",
    contentful: "bg-blue-100 text-blue-700",
    sanity: "bg-red-100 text-red-800",
    prismic: "bg-purple-100 text-purple-700",
    woocommerce: "bg-purple-100 text-purple-800",
  };

  // Buscar si el string contiene alguna de las palabras clave
  for (const [key, color] of Object.entries(colorMap)) {
    if (techLower.includes(key)) {
      return color;
    }
  }

  return "bg-gray-100 text-gray-700"; // Color gris por defecto
};
