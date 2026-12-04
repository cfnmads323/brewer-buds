// add 'img' path when elements ready
// color is a placeholder for logic to run
// cups use 'back' and 'forth' images so the drink is in between the 2 images

export const cups = [
    { id: "glass", label: "Glass", color: "#7a5c4a",
        back: "/cups/glass-back.png", front: "/cups/glass-front.png",
        thumb: "/cups/glass.png"
    },
    { id: "fluted", label: "Fluted", color: "#7a5c4a",
        back: "/cups/fluted-back.png", front: "/cups/fluted-front.png",
        thumb: "/cups/fluted.png"
     },
     { id: "mug", label: "Mug", color: "#7a5c4a",
        back: "/cups/mug-back.png", front: "/cups/mug-front.png",
        thumb: "/cups/mug.png"
     },
];

export const bases = [
    { id: "coffee", label: "Coffee", color: "#7b4a2b",
        img: "/bases/coffee.png", thumb: "/bases/coffee-thumb.png" 
    },
    { id: "tea", label: "Tea", color: "#c98a3c", 
        img: "/bases/tea.png", thumb: "/bases/tea-thumb.png"
    },
    { id: "matcha", label: "Matcha", color: "#abbf9b",
        img: "/bases/matcha.png", thumb: "/bases/matcha-thumb.png"
     },
    { id: "water", label: "Water", color: "#bfe0ea",
        img: "/bases/water.png", thumb: "/bases/water-thumb.png"
     },
    { id: "smoothie", label: "Smoothie", color: "#e7a6b5",
        img: "/bases/smoothie.png", thumb: "/bases/smoothie-thumb.png"
     },
];

export const milks = [
    { id: "none", label: "No milk", color: "#e6e2d7", thumb: "/milks/none-thumb.png" },
    { id: "whole", label: "Whole", color: "#f6f1e6",
        img: "/milks/whole.png", thumb: "/milks/whole-thumb.png" 
    },
    { id: "oat", label: "Oat", color: "#e8d2ae",
        img: "/milks/oat.png", thumb: "/milks/oat-thumb.png" 
    },
    { id: "almond", label: "Almond", color: "#efe0c8",
        img: "/milks/almond.png", thumb: "/milks/almond-thumb.png" 
    },
    { id: "soy", label: "Soy", color: "#f1e7c6",
    img: "/milks/soy.png", thumb: "/milks/soy-thumb.png" 
    },
];

export const syrups = [
    { id: "vanilla", label: "Vanilla", color: "#f2dfa4",
        img: "/syrups/vanilla.png", thumb: "/syrups/vanilla-thumb.png" 
    },
    { id: "caramel", label: "Caramel", color: "#c98a4b",
        img: "/syrups/caramel.png", thumb: "/syrups/caramel-thumb.png" 
    },
    { id: "chocolate", label: "Chocolate", color: "#3b1b0e",
        img: "/syrups/chocolate.png", thumb: "/syrups/chocolate-thumb.png" 
    },
    { id: "lavender", label: "Lavender", color: "#b9a6d8",
        img: "/syrups/lavender.png", thumb: "/syrups/lavender-thumb.png" 
    },
    { id: "strawberry", label: "Strawberry", color: "#d9576b",
        img: "/syrups/strawberry.png", thumb: "/syrups/strawberry-thumb.png" 
    },
];

export const toppings = [
    { id: "whipped", label: "Whipped Cream", color: "#fcf8ee",
        img: "/toppings/whipped.png", thumb: "/topping/whipped-thumb.png"
     },
    { id: "foam", label: "Cold Foam", color: "#EFE9DA",
        img: "/toppings/foam.png", thumb: "/toppings/foam-thumb.png"
     },
];