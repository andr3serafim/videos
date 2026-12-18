import { Composition } from "remotion";
import { NanquimEiffel } from "./NanquimEiffel";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="NanquimEiffel"
        component={NanquimEiffel}
        durationInFrames={450}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
